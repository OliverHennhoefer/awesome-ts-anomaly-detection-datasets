"""Generate the data-preview figures used on the documentation pages.

Usage:
    python tools/docs/fetch_data.py          # download the openly reachable sources
    python tools/docs/figures.py [slug ...]  # render all (or selected) figures

Figures are written to docs/assets/figures/<slug>/ and committed, so building
the site never requires the raw data. Every function here reads only the
original files published by the dataset authors (see fetch_data.py for the
exact sources) and draws with the shared style in figstyle.py.
"""

from __future__ import annotations

import ast
import csv
import glob
import gzip
import json
import os
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import figstyle as fs  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402

DATA = Path(os.environ.get("TSAD_DATA", Path(__file__).resolve().parents[2] / ".data"))
FIGS: dict[str, callable] = {}


def fig(slug):
    def wrap(fn):
        FIGS[slug] = fn
        return fn

    return wrap


def repo(name: str) -> Path:
    return DATA / name.replace("/", "_")


# --------------------------------------------------------------------------- #
# Univariate
# --------------------------------------------------------------------------- #


@fig("aiops-2018-kpi")
def aiops_kpi():
    df = pd.read_csv(repo("NetManAIOps/KPI-Anomaly-Detection") / "Preliminary_dataset" / "train.csv")
    groups = dict(tuple(df.groupby("KPI ID")))
    rates = df.groupby("KPI ID").label.mean().sort_values()
    picks = [rates.index[len(rates) // 2], rates.index[-4], rates.index[-1]]
    f, axes = plt.subplots(3, 1, figsize=(fs.WIDTH, 5.2))
    for ax, kid in zip(axes, picks):
        g = groups[kid].sort_values("timestamp")
        g = g.iloc[: 14 * 1440]  # first two weeks at 1-minute resolution
        t = pd.to_datetime(g.timestamp, unit="s")
        fs.series(ax, t, g.value.values, g.label.values == 1, lw=0.6, shade_min=pd.Timedelta(minutes=40))
        ax.set_title(f"KPI {kid[:8]}…  ·  {100 * groups[kid].label.mean():.1f}% of points labelled", fontsize=9)
        ax.set_yticks([])
    fs.anomaly_legend(axes[0])
    f.tight_layout(h_pad=1.0)
    fs.save(f, "aiops-2018-kpi", "series")

    f, ax = fs.figure(2.6)
    ax.hist(100 * rates.values, bins=np.arange(0, 9.5, 0.5), color=fs.ACCENT, rwidth=0.88)
    ax.set_xlabel("Labelled anomalous points per KPI (%)")
    ax.set_ylabel("KPIs")
    ax.set_title(f"Anomaly rate across the {len(rates)} preliminary-round KPIs")
    fs.save(f, "aiops-2018-kpi", "rates")


@fig("lead")
def lead():
    p = DATA / "extract" / "lead" / "lead1.0-small.csv"
    df = pd.read_csv(p, parse_dates=["timestamp"])
    rates = df.groupby("building_id").anomaly.mean()
    cand = rates[(rates > 0.01) & (rates < 0.05)].index
    bid = cand[3] if len(cand) > 3 else rates.idxmax()
    g = df[df.building_id == bid].sort_values("timestamp")
    f, ax = fs.figure(2.8)
    fs.series(ax, g.timestamp, g.meter_reading.values, g.anomaly.values == 1, points=True, lw=0.5)
    ax.set_title(f"Building {bid}: hourly electricity meter reading, 2016")
    ax.set_ylabel("Meter reading (kWh)")
    fs.anomaly_legend(ax, points=True)
    fs.save(f, "lead", "series")

    f, ax = fs.figure(2.4)
    ax.hist(100 * rates.values, bins=np.arange(0, 10.5, 0.5), color=fs.ACCENT, rwidth=0.88)
    ax.set_xlabel("Labelled anomalous readings per building (%)")
    ax.set_ylabel("Buildings")
    ax.set_title(f"Anomaly rate across the {len(rates)} buildings in the public sample")
    fs.save(f, "lead", "rates")


@fig("mgab")
def mgab():
    df = pd.read_csv(repo("MarkusThill/MGAB") / "1.csv", index_col=0)
    y, a = df.value.values, df.is_anomaly.values == 1
    runs = fs.intervals(a)
    f, axes = plt.subplots(2, 1, figsize=(fs.WIDTH, 4.6), gridspec_kw={"height_ratios": [1, 1.2]})
    fs.series(axes[0], np.arange(len(y)), y, a, lw=0.25)
    axes[0].set_title("MGAB series 1: 100,000 points, 10 injected anomalies")
    s, e = runs[4]
    c = (s + e) // 2
    lo, hi = c - 1500, c + 1500
    x = np.arange(lo, hi)
    fs.series(axes[1], x, y[lo:hi], a[lo:hi], lw=0.9)
    axes[1].set_title("Zoom on one anomaly: the deviation is barely visible to the eye")
    axes[1].set_xlabel("Time step")
    fs.anomaly_legend(axes[0])
    f.tight_layout(h_pad=1.2)
    fs.save(f, "mgab", "series")


@fig("microsoft-cloud-monitoring")
def ms_cloud():
    root = repo("microsoft/cloud-monitoring-dataset") / "data"
    files = sorted(root.glob("*/*.csv"))
    picks = []
    seen = set()
    for p in files:
        d = pd.read_csv(p)
        if d.Label.sum() > 0 and p.parent.name not in seen:
            picks.append((p, d))
            seen.add(p.parent.name)
        if len(picks) == 4:
            break
    f, axes = plt.subplots(len(picks), 1, figsize=(fs.WIDTH, 1.55 * len(picks) + 0.4))
    for ax, (p, d) in zip(axes, picks):
        t = pd.to_datetime(d.TimeStamp.astype(str).str.strip('"'))
        fs.series(ax, t, d.Value.values, d.Label.values == 1, points=True, lw=0.6)
        ax.set_title(f"{p.parent.name.replace('-', ' ')}  ·  {p.stem}", fontsize=9)
        ax.set_yticks([])
    fs.anomaly_legend(axes[0], points=True)
    f.tight_layout(h_pad=0.8)
    fs.save(f, "microsoft-cloud-monitoring", "series")

    counts = Counter(p.parent.name.replace("-", " ") for p in files)
    f, ax = fs.figure(2.6)
    labels, vals = zip(*counts.most_common())
    fs.hbar(ax, labels, vals, xlabel="Time series")
    ax.set_title(f"{len(files)} series across {len(counts)} telemetry domains")
    fs.save(f, "microsoft-cloud-monitoring", "domains")


# --------------------------------------------------------------------------- #
# IT operations
# --------------------------------------------------------------------------- #


@fig("smd")
def smd():
    root = repo("NetManAIOps/OmniAnomaly") / "ServerMachineDataset"
    X = np.loadtxt(root / "test" / "machine-1-1.txt", delimiter=",")
    y = np.loadtxt(root / "test_label" / "machine-1-1.txt") == 1
    var = X.std(axis=0)
    idx = sorted(np.argsort(var)[::-1][:7])
    fig, _ = fs.channels(np.arange(len(X)), X[:, idx], [f"dim {i}" for i in idx], y,
                         title="machine-1-1, test split: 7 most variable of 38 metrics (min-max scaled)",
                         xlabel="Minute")
    fs.save(fig, "smd", "series")

    rates = {}
    for p in sorted((root / "test_label").glob("*.txt")):
        rates[p.stem.replace("machine-", "")] = 100 * np.loadtxt(p).mean()
    s = pd.Series(rates).sort_values(ascending=False)
    f, ax = fs.figure(2.8)
    ax.bar(range(len(s)), s.values, color=fs.ACCENT, width=0.7)
    ax.set_xticks(range(len(s)), s.index, rotation=90, fontsize=7.5)
    ax.set_ylabel("Anomalous test points (%)")
    ax.set_title("Test-split anomaly rate per machine")
    ax.tick_params(axis="x", length=0)
    fs.save(f, "smd", "rates")


@fig("psm")
def psm():
    root = repo("eBay/RANSynCoders") / "data"
    X = pd.read_csv(root / "test.csv")
    y = pd.read_csv(root / "test_label.csv").label.values == 1
    t = X.pop("timestamp_(min)").values
    lo, hi = 20000, 45000
    var = X.iloc[lo:hi].std()
    cols = sorted(var.sort_values(ascending=False).index[:6], key=lambda c: int(c.split("_")[1]))
    fig, _ = fs.channels(t[lo:hi], X[cols].values[lo:hi], [c.replace("feature_", "f") for c in cols], y[lo:hi],
                         title="Test split, minutes 20,000 to 45,000: 6 of 25 anonymised features",
                         xlabel="Minute (timestamp as released)")
    fs.save(fig, "psm", "series")


@fig("exathlon")
def exathlon():
    gt = pd.read_csv(DATA / "extract" / "exathlon" / "data" / "raw" / "ground_truth.csv")
    counts = gt.anomaly_type.str.replace("_", " ").value_counts()
    f, ax = fs.figure(2.5)
    fs.hbar(ax, counts.index, counts.values, xlabel="Labelled anomaly instances")
    ax.set_title(f"{len(gt)} ground-truth events across {gt.trace_name.nunique()} disturbed traces")
    fs.save(f, "exathlon", "types")

    df = pd.read_csv(DATA / "extract" / "exathlon" / "1_2_100000_68.csv")
    t = pd.to_datetime(df.t, unit="s")
    rows = gt[gt.trace_name == "1_2_100000_68"]
    mask = np.zeros(len(df), bool)
    for _, r in rows.iterrows():
        end = r.extended_effect_end if not np.isnan(r.extended_effect_end) else r.root_cause_end
        mask |= (df.t >= r.root_cause_start) & (df.t <= end)
    want = [
        "1_driver_StreamingMetrics_streaming_lastCompletedBatch_processingDelay_value",
        "1_driver_StreamingMetrics_streaming_lastCompletedBatch_totalDelay_value",
        "1_driver_jvm_heap_used_value",
        "1_driver_StreamingMetrics_streaming_totalReceivedRecords_value",
    ]
    cols = [c for c in want if c in df.columns]
    if len(cols) < 3:
        cols = list(df.drop(columns="t").std().sort_values(ascending=False).index[:4])
    names = [re.sub(r"^1_driver_(StreamingMetrics_streaming_)?", "", c).replace("lastCompletedBatch_", "")
             .replace("_value", "") for c in cols]
    fig, _ = fs.channels(t, df[cols].ffill().values, names, mask,
                         title="Trace 1_2_100000_68 (bursty input until crash): 4 of 2,283 Spark metrics",
                         height=0.75)
    fs.save(fig, "exathlon", "series")


# --------------------------------------------------------------------------- #
# Security
# --------------------------------------------------------------------------- #


@fig("hai")
def hai():
    df = pd.read_csv(repo("icsdataset/hai") / "hai-21.03" / "test1.csv.gz")
    t = pd.to_datetime(df.time)
    a = df.attack.values == 1
    runs = fs.intervals(a)
    s0 = max(0, runs[0][0] - 3 * 3600)
    e0 = min(len(df), s0 + 12 * 3600)
    sl = slice(s0, e0)
    feats = df.drop(columns=[c for c in df.columns if c.startswith("attack") or c == "time"])
    seg = feats.iloc[sl]
    seg = seg.loc[:, seg.std() > 1e-6]
    # pick channels that move most during attacks relative to normal variability
    z = (seg[a[sl]].mean() - seg[~a[sl]].mean()).abs() / (seg[~a[sl]].std() + 1e-9)
    cols = sorted(z.sort_values(ascending=False).index[:6])
    fig, _ = fs.channels(t[sl], seg[cols].values, cols, a[sl],
                         title=f"HAI 21.03 test1: 12 hours around the first attacks, 6 of {feats.shape[1]} tags")
    fs.save(fig, "hai", "series")


# --------------------------------------------------------------------------- #
# Industrial / process
# --------------------------------------------------------------------------- #

THREEW_NAMES = {
    0: "Normal operation",
    1: "Abrupt increase of BSW",
    2: "Spurious closure of DHSV",
    3: "Severe slugging",
    4: "Flow instability",
    5: "Rapid productivity loss",
    6: "Quick restriction in PCK",
    7: "Scaling in PCK",
    8: "Hydrate in production line",
    9: "Hydrate in service line",
}


@fig("3w")
def threew():
    names = (DATA / "extract" / "3w_files.txt").read_text().split()
    rows = []
    for n in names:
        m = re.match(r"dataset/(\d)/(WELL|SIMULATED|DRAWN)", n)
        if m:
            rows.append((int(m.group(1)), m.group(2)))
    df = pd.DataFrame(rows, columns=["cls", "src"])
    tab = df.value_counts().unstack(fill_value=0).reindex(columns=["WELL", "SIMULATED", "DRAWN"], fill_value=0)
    tab = tab.sort_index(ascending=False)
    f, ax = fs.figure(3.4)
    left = np.zeros(len(tab))
    colors = {"WELL": fs.ACCENT, "SIMULATED": fs.ACCENT_2, "DRAWN": fs.ACCENT_3}
    labels = {"WELL": "Real (well)", "SIMULATED": "Simulated", "DRAWN": "Hand-drawn"}
    for src in tab.columns:
        ax.barh(range(len(tab)), tab[src].values, left=left, color=colors[src], height=0.62,
                label=labels[src], edgecolor="white", linewidth=1.0)
        left += tab[src].values
    for i, v in enumerate(left):
        ax.text(v + 6, i, f"{int(v)}", va="center", fontsize=8, color=fs.MUTED)
    ax.set_yticks(range(len(tab)), [f"{c} · {THREEW_NAMES[c]}" for c in tab.index])
    ax.grid(axis="x")
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Instances (files)")
    ax.set_title(f"3W 2.0.0: {len(df):,} instances by event class and source")
    ax.legend(loc="lower right")
    fs.save(f, "3w", "composition")

    p = next((DATA / "petrobras_3W" / "dataset" / "1").glob("WELL-*.parquet"))
    d = pd.read_parquet(p)
    if "timestamp" in d.columns:
        d = d.set_index("timestamp")
    cls = d["class"].fillna(0).astype(float).values
    cols = [c for c in ["P-ANULAR", "P-TPT", "T-TPT", "P-MON-CKP", "T-JUS-CKP", "P-JUS-CKGL"]
            if c in d.columns and d[c].notna().mean() > 0.5 and d[c].std() > 0][:6]
    trans = (cls >= 100)
    steady = (cls > 0) & (cls < 100)
    f, axes = plt.subplots(len(cols), 1, figsize=(fs.WIDTH, 0.8 * len(cols) + 0.8), sharex=True)
    for i, (ax, c) in enumerate(zip(axes, cols)):
        ax.plot(d.index, d[c].values, color=fs.INK, lw=0.8)
        for s, e in fs.intervals(trans):
            ax.axvspan(d.index[s], d.index[min(e, len(d) - 1)], color=fs.ACCENT_2, alpha=0.18, lw=0)
        for s, e in fs.intervals(steady):
            ax.axvspan(d.index[s], d.index[min(e, len(d) - 1)], color=fs.ANOMALY, alpha=0.18, lw=0)
        ax.set_ylabel(c, rotation=0, ha="right", va="center", fontsize=8, color=fs.MUTED)
        ax.set_yticks([])
        ax.grid(False)
        ax.spines["left"].set_visible(False)
        if i < len(cols) - 1:
            ax.tick_params(axis="x", length=0)
            ax.spines["bottom"].set_visible(False)
    axes[0].set_title(f"Real instance {p.stem}: class 1, abrupt increase of BSW")
    axes[-1].legend(handles=[Patch(color=fs.ACCENT_2, alpha=0.3, label="Transient (label 101)"),
                             Patch(color=fs.ANOMALY, alpha=0.3, label="Steady state of event (label 1)")],
                    loc="upper right", bbox_to_anchor=(1, -0.45), ncols=2)
    fig_ = f
    fig_.align_ylabels(axes)
    fs.save(fig_, "3w", "series")


@fig("skab")
def skab():
    root = repo("waico/SKAB") / "data"
    p = root / "valve1" / "1.csv"
    d = pd.read_csv(p, sep=";", parse_dates=["datetime"])
    cols = [c for c in d.columns if c not in ("datetime", "anomaly", "changepoint")]
    fig, axes = fs.channels(d.datetime, d[cols].values, [c.replace("RMS", " RMS") for c in cols], d.anomaly.values == 1,
                            title="Run valve1/1: all 8 sensors, ~1 Hz", height=0.5)
    for ax in axes:
        for x in d.datetime[d.changepoint == 1]:
            ax.axvline(x, color=fs.ANOMALY, lw=0.8, ls=(0, (2, 2)))
    fs.save(fig, "skab", "series")

    runs = []
    for p in sorted(root.glob("*/[0-9]*.csv")):
        if p.parent.name == "anomaly-free":
            continue
        x = pd.read_csv(p, sep=";")
        runs.append((f"{p.parent.name}/{p.stem}", 100 * x.anomaly.mean(), p.parent.name))
    runs.sort(key=lambda r: (r[2], int(r[0].split("/")[1])))
    f, ax = fs.figure(2.6)
    groups = {"other": fs.ACCENT_3, "valve1": fs.ACCENT, "valve2": fs.ACCENT_2}
    ax.bar(range(len(runs)), [r[1] for r in runs], color=[groups[r[2]] for r in runs], width=0.72)
    ax.set_xticks(range(len(runs)), [r[0].split("/")[1] for r in runs], fontsize=7)
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel("Anomalous points (%)")
    ax.set_title(f"Share of labelled points per run ({len(runs)} runs)")
    ax.legend(handles=[Patch(color=c, label=k) for k, c in groups.items()], loc="upper right", ncols=3)
    ax.set_ylim(0, 60)
    fs.save(f, "skab", "rates")


# --------------------------------------------------------------------------- #
# Space
# --------------------------------------------------------------------------- #


@fig("nasa-smap-msl")
def smap_msl():
    d = pd.read_csv(repo("khundman/telemanom") / "labeled_anomalies.csv")
    d["seqs"] = d.anomaly_sequences.apply(ast.literal_eval)
    d["frac"] = d.apply(lambda r: sum(e - s + 1 for s, e in r.seqs) / r.num_values, axis=1)
    pos = []
    for _, r in d.iterrows():
        for s, e in r.seqs:
            pos.append((r.spacecraft, (s + e) / 2 / r.num_values))
    pos = pd.DataFrame(pos, columns=["sc", "p"])
    f, axes = plt.subplots(1, 2, figsize=(fs.WIDTH, 2.8))
    bins = np.linspace(0, 60, 13)
    for sc, c in [("SMAP", fs.ACCENT), ("MSL", fs.ACCENT_2)]:
        axes[0].hist(100 * d[d.spacecraft == sc].frac, bins=bins, color=c, alpha=0.85, label=sc, rwidth=0.9,
                     histtype="bar")
        axes[1].hist(pos[pos.sc == sc].p, bins=np.linspace(0, 1, 11), color=c, alpha=0.85, label=sc, rwidth=0.9)
    axes[0].set_xlabel("Labelled share of the test series (%)")
    axes[0].set_ylabel("Channels")
    axes[0].set_title("Anomaly density per channel")
    axes[1].set_xlabel("Relative position of anomaly centre in test series")
    axes[1].set_ylabel("Anomalies")
    axes[1].set_title("Where anomalies sit")
    axes[1].legend(loc="upper left")
    f.tight_layout(w_pad=2)
    fs.save(f, "nasa-smap-msl", "labels")


@fig("esa-ad")
def esa():
    d = pd.read_csv(repo("kplabs-pl/ESA-ADB") / "data" / "preprocessed" / "datasets.csv")
    d = d[d.dataset_name.str.endswith("_months")].copy()
    d["months"] = d.dataset_name.str.extract(r"(\d+)_months").astype(int)
    f, ax = fs.figure(2.6)
    for mission, c in [("ESA-Mission1", fs.ACCENT), ("ESA-Mission2", fs.ACCENT_2)]:
        g = d[d.collection_name == mission].sort_values("months")
        if len(g):
            ax.plot(g.months, 100 * g.contamination, marker="o", ms=5, color=c, lw=1.6, label=mission.replace("ESA-", ""))
    ax.set_xlabel("Training window (months of telemetry)")
    ax.set_ylabel("Anomalous share of training data (%)")
    ax.set_title("Contamination of the ESA-ADB training splits")
    ax.legend()
    fs.save(f, "esa-ad", "contamination")


# --------------------------------------------------------------------------- #
# Benchmark collections
# --------------------------------------------------------------------------- #


@fig("nab")
def nab():
    root = repo("numenta/NAB")
    win = json.load(open(root / "labels" / "combined_windows.json"))
    p = "realKnownCause/machine_temperature_system_failure.csv"
    d = pd.read_csv(root / "data" / p, parse_dates=["timestamp"])
    f, ax = fs.figure(2.6)
    ax.plot(d.timestamp, d.value, color=fs.INK, lw=0.6)
    for s, e in win[p]:
        ax.axvspan(pd.Timestamp(s), pd.Timestamp(e), color=fs.ANOMALY, alpha=0.16, lw=0)
    ax.set_title("realKnownCause/machine_temperature_system_failure, with NAB anomaly windows")
    ax.set_ylabel("Temperature sensor")
    fs.anomaly_legend(ax, loc="lower left")
    ax.legend_.get_texts()[0].set_text("Anomaly window")
    fs.save(f, "nab", "series")

    names = Counter(k.split("/")[0] for k in win)
    f, ax = fs.figure(2.4)
    labels, vals = zip(*names.most_common())
    fs.hbar(ax, labels, vals, xlabel="Series")
    ax.set_title(f"{sum(vals)} series in {len(vals)} categories")
    fs.save(f, "nab", "composition")


@fig("nyc-taxi")
def nyc_taxi():
    root = repo("numenta/NAB")
    win = json.load(open(root / "labels" / "combined_windows.json"))
    p = "realKnownCause/nyc_taxi.csv"
    d = pd.read_csv(root / "data" / p, parse_dates=["timestamp"])
    f, ax = fs.figure(2.8)
    ax.plot(d.timestamp, d.value / 1000, color=fs.INK, lw=0.45)
    for s, e in win[p]:
        ax.axvspan(pd.Timestamp(s), pd.Timestamp(e), color=fs.ANOMALY, alpha=0.16, lw=0)
    events = ["NYC Marathon", "Thanksgiving", "Christmas", "New Year", "Blizzard"]
    for (s, e), name in zip(win[p], events):
        ax.text(pd.Timestamp(s) + (pd.Timestamp(e) - pd.Timestamp(s)) / 2, ax.get_ylim()[1] * 0.98, name,
                ha="center", va="top", fontsize=7.5, color=fs.MUTED)
    ax.set_ylabel("Passengers per 30 min (thousands)")
    ax.set_title("NYC taxi passenger counts, Jul 2014 to Jan 2015, with the five NAB anomaly windows")
    fs.save(f, "nyc-taxi", "series")


@fig("tsb-ad")
def tsb_ad():
    root = repo("TheDatumOrg/TSB-AD") / "Datasets" / "File_List"
    f, axes = plt.subplots(1, 2, figsize=(fs.WIDTH, 4.2))
    for ax, name, title in [(axes[0], "TSB-AD-U.csv", "TSB-AD-U"), (axes[1], "TSB-AD-M.csv", "TSB-AD-M")]:
        files = pd.read_csv(root / name).file_name
        src = files.str.split("_").str[1].value_counts()
        fs.hbar(ax, src.index, src.values)
        ax.set_title(f"{title}: {len(files)} series from {len(src)} sources", fontsize=9.5)
        ax.tick_params(axis="y", labelsize=7.5)
    f.tight_layout(w_pad=3)
    fs.save(f, "tsb-ad", "composition")

    d = pd.read_csv(repo("TheDatumOrg/TSB-AD") / "Datasets" / "TSB-AD-U" / "001_NAB_id_1_Facility_tr_1007_1st_2014.csv")
    f, ax = fs.figure(2.4)
    fs.series(ax, np.arange(len(d)), d.iloc[:, 0].values, d.Label.values == 1, lw=0.7)
    ax.axvline(1007, color=fs.MUTED, lw=0.8, ls=(0, (3, 2)))
    ax.text(1007, ax.get_ylim()[1], "  train | test", va="top", fontsize=8, color=fs.MUTED)
    ax.set_title("Example file 001_NAB_id_1_Facility_tr_1007_1st_2014: split point and first anomaly encoded in the name")
    fs.anomaly_legend(ax, loc="lower right")
    fs.save(f, "tsb-ad", "example")


@fig("tsb-uad")
def tsb_uad():
    root = repo("TheDatumOrg/TSB-UAD") / "data"
    d = np.loadtxt(root / "benchmark" / "ECG" / "MBA_ECG805_data.out", delimiter=",")
    s = np.loadtxt(root / "synthetic" / "MBA_ECG805_data_12.out", delimiter=",")
    a = np.loadtxt(root / "artificial" / "Symbols_2_0.02_5.out", delimiter=",")
    f, axes = plt.subplots(3, 1, figsize=(fs.WIDTH, 5.0))
    sl = slice(0, 3000)
    fs.series(axes[0], np.arange(3000), d[sl, 0], d[sl, 1] == 1, lw=0.7)
    axes[0].set_title("Public: MBA_ECG805 (ECG from the MIT-BIH Supraventricular Arrhythmia DB)")
    fs.series(axes[1], np.arange(3000), s[sl, 0], s[sl, 1] == 1, lw=0.7)
    axes[1].set_title("Synthetic: the same record after a TSB-UAD transformation")
    fs.series(axes[2], np.arange(len(a)), a[:, 0], a[:, 1] == 1, lw=0.7)
    axes[2].set_title("Artificial: UCR 'Symbols' classes stitched together, minority class labelled anomalous")
    for ax in axes:
        ax.set_yticks([])
    fs.anomaly_legend(axes[0])
    f.tight_layout(h_pad=1.0)
    fs.save(f, "tsb-uad", "families")


@fig("mit-bih-svdb")
def svdb():
    root = repo("TheDatumOrg/TSB-UAD") / "data"
    d = np.loadtxt(root / "benchmark" / "ECG" / "MBA_ECG805_data.out", delimiter=",")
    lab = d[:, 1] == 1
    runs = fs.intervals(lab)
    c = runs[min(2, len(runs) - 1)][0]
    lo, hi = max(0, c - 900), c + 900
    f, axes = plt.subplots(2, 1, figsize=(fs.WIDTH, 4.2), gridspec_kw={"height_ratios": [1, 1.2]})
    fs.series(axes[0], np.arange(len(d)), d[:, 0], lab, lw=0.25)
    axes[0].set_title(f"Record 805 as distributed in TSB-UAD: {len(d):,} samples, {len(runs)} labelled beats")
    fs.series(axes[1], np.arange(lo, hi), d[lo:hi, 0], lab[lo:hi], lw=0.9)
    axes[1].set_title("Zoom: non-normal beats labelled as anomalies")
    axes[1].set_xlabel("Sample (128 Hz)")
    for ax in axes:
        ax.set_yticks([])
    fs.anomaly_legend(axes[0])
    f.tight_layout(h_pad=1.2)
    fs.save(f, "mit-bih-svdb", "series")


@fig("mtsbench")
def mtsbench():
    d = pd.read_csv(repo("PLAN-Lab/mTSBench") / "Datasets" / "data_summary.csv")
    d["dataset"] = d.Folder.str.split("/").str[-1]
    test = d[d.File.str.contains("_test")]
    counts = test.dataset.value_counts()
    f, ax = fs.figure(4.2)
    fs.hbar(ax, counts.index, counts.values, xlabel="Test series")
    ax.set_title(f"{len(test)} test series from {len(counts)} source datasets")
    ax.tick_params(axis="y", labelsize=7.5)
    fs.save(f, "mtsbench", "composition")


@fig("gutentag")
def gutentag():
    from gutenTAG import GutenTAG

    kinds = [
        ("Platform", {"kinds": [{"kind": "platform", **{"value": 0.0}}]}),
        ("Variance", {"kinds": [{"kind": "variance", **{"variance": 0.25}}]}),
        ("Frequency", {"kinds": [{"kind": "frequency", **{"frequency_factor": 2.0}}]}),
        ("Amplitude", {"kinds": [{"kind": "amplitude", **{"amplitude_factor": 2.0}}]}),
        ("Pattern", {"kinds": [{"kind": "pattern", **{"sinusoid_k": 3.0}}]}),
        ("Extremum", {"kinds": [{"kind": "extremum", **{"min": False, "local": False}}]}),
        ("Mean shift", {"kinds": [{"kind": "mean", **{"offset": 0.6}}]}),
        ("Trend", {"kinds": [{"kind": "trend", **{"oscillation": {"kind": "polynomial", "polynomial": [2, 2]}}}]}),
    ]
    series = []
    for i, (name, a) in enumerate(kinds):
        length = 1 if name == "Extremum" else 120
        cfg = {
            "timeseries": [
                {
                    "name": f"demo-{i}",
                    "length": 1000,
                    "base-oscillations": [{"kind": "sine", "frequency": 8.0, "amplitude": 1.0, "variance": 0.03}],
                    "anomalies": [{"position": "middle", "length": length, "channel": 0, **a}],
                }
            ]
        }
        g = GutenTAG(seed=42)
        g.load_config_dict(cfg)
        res = g.generate(return_timeseries=True)
        ts = res[0].timeseries
        vcol = [c for c in ts.columns if c not in ("timestamp", "is_anomaly")][0]
        series.append((name, ts[vcol].values, ts["is_anomaly"].values == 1))
    f, axes = plt.subplots(2, 4, figsize=(fs.WIDTH, 3.6))
    for ax, (name, y, m) in zip(axes.ravel(), series):
        fs.series(ax, np.arange(len(y)), y, m, lw=0.7, shade_min=12)
        ax.set_title(name, fontsize=9)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.grid(False)
    f.suptitle("GutenTAG anomaly kinds injected into the same sine base oscillation", x=0.01, ha="left",
               fontsize=10, fontweight="semibold")
    f.tight_layout()
    fs.save(f, "gutentag", "kinds")


# --------------------------------------------------------------------------- #
# Guide figures (illustrations, clearly labelled as synthetic)
# --------------------------------------------------------------------------- #


@fig("guide")
def guide():
    rng = np.random.default_rng(7)
    # Point adjustment illustration
    n = 200
    truth = np.zeros(n, bool)
    truth[60:110] = True
    truth[150:165] = True
    pred = np.zeros(n, bool)
    pred[[83, 158, 20]] = True
    adj = pred.copy()
    for s, e in fs.intervals(truth):
        if pred[s:e].any():
            adj[s:e] = True
    f, axes = plt.subplots(3, 1, figsize=(fs.WIDTH, 2.6), sharex=True)
    for ax, m, title, col in [
        (axes[0], truth, "Ground truth: two anomalous segments", fs.ANOMALY),
        (axes[1], pred, "Detector output: three isolated alarms (two inside segments, one false)", fs.INK),
        (axes[2], adj, "After point adjustment: every point of a touched segment counts as detected", fs.ACCENT),
    ]:
        for s, e in fs.intervals(m):
            ax.axvspan(s, max(e, s + 1.2), color=col, alpha=0.6 if col != fs.ANOMALY else 0.35, lw=0)
        ax.set_yticks([])
        ax.grid(False)
        ax.spines["left"].set_visible(False)
        ax.set_title(title, fontsize=8.5, loc="left", pad=3)
        ax.set_xlim(0, n)
    axes[-1].set_xlabel("Time step (synthetic illustration)")
    f.tight_layout(h_pad=0.6)
    fs.save(f, "guide", "point-adjustment")

    # PA inflation: random scores on a label vector with long segments
    def f1(y, p):
        tp = (y & p).sum()
        fp = (~y & p).sum()
        fn = (y & ~p).sum()
        return 2 * tp / max(1, 2 * tp + fp + fn)

    n = 20000
    y = np.zeros(n, bool)
    for s in rng.choice(np.arange(200, n - 600), 12, replace=False):
        y[s : s + rng.integers(100, 500)] = True
    rates = np.logspace(-3.5, -0.5, 25)
    raw, pa = [], []
    for r in rates:
        a, b = [], []
        for _ in range(30):  # average over repetitions for a smooth curve
            p = rng.random(n) < r
            q = p.copy()
            for s, e in fs.intervals(y):
                if p[s:e].any():
                    q[s:e] = True
            a.append(f1(y, p))
            b.append(f1(y, q))
        raw.append(np.mean(a))
        pa.append(np.mean(b))
    f, ax = fs.figure(2.6)
    ax.plot(rates * 100, pa, color=fs.ACCENT, lw=2, label="F1 with point adjustment")
    ax.plot(rates * 100, raw, color=fs.INK, lw=2, label="Point-wise F1")
    ax.set_xscale("log")
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}"))
    ax.set_xlabel("Share of time steps flagged at random (%)")
    ax.set_ylabel("F1")
    ax.set_ylim(0, 1)
    ax.set_title(f"Random alarms on a synthetic label vector, mean of 30 draws ({100 * y.mean():.0f}% anomalous, 12 segments)")
    ax.legend(loc="upper left")
    fs.save(f, "guide", "pa-inflation")

    # anomaly taxonomy
    t = np.arange(600)
    base = np.sin(2 * np.pi * t / 60)
    cases = []
    y1 = base + rng.normal(0, 0.05, len(t)); y1[300] += 2.4
    m1 = np.zeros(len(t), bool); m1[300] = True
    cases.append(("Point (global)", y1, m1))
    y2 = base + rng.normal(0, 0.05, len(t)); y2[285:300] = 0.0 + rng.normal(0, 0.05, 15)
    m2 = np.zeros(len(t), bool); m2[285:300] = True
    cases.append(("Contextual", y2, m2))
    y3 = base + rng.normal(0, 0.05, len(t)); y3[270:360] = np.sin(2 * np.pi * t[270:360] / 20)
    m3 = np.zeros(len(t), bool); m3[270:360] = True
    cases.append(("Collective (pattern)", y3, m3))
    y4 = base + rng.normal(0, 0.05, len(t)); y4[300:] += 1.2
    m4 = np.zeros(len(t), bool); m4[300:330] = True
    cases.append(("Level shift / change point", y4, m4))
    f, axes = plt.subplots(1, 4, figsize=(fs.WIDTH, 1.9), sharey=True)
    for ax, (name, y_, m_) in zip(axes, cases):
        fs.series(ax, t, y_, m_, lw=0.8, shade_min=8)
        ax.set_title(name, fontsize=9)
        ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    f.tight_layout()
    fs.save(f, "guide", "taxonomy")

    # Positional bias from SMAP/MSL label file (real labels)
    d = pd.read_csv(repo("khundman/telemanom") / "labeled_anomalies.csv")
    d["seqs"] = d.anomaly_sequences.apply(ast.literal_eval)
    ends = [e / r.num_values for _, r in d.iterrows() for s, e in r.seqs]
    root = repo("numenta/NAB")
    win = json.load(open(root / "labels" / "combined_windows.json"))
    nab_pos = []
    for k, ws in win.items():
        dd = pd.read_csv(root / "data" / k, usecols=["timestamp"], parse_dates=["timestamp"]) if (root / "data" / k).exists() else None
        if dd is None:
            continue
        t0, t1 = dd.timestamp.iloc[0], dd.timestamp.iloc[-1]
        for s, e in ws:
            nab_pos.append((pd.Timestamp(e) - t0) / (t1 - t0))
    f, axes = plt.subplots(1, 2, figsize=(fs.WIDTH, 2.5), sharey=False)
    axes[0].hist(ends, bins=np.linspace(0, 1, 11), color=fs.ACCENT, rwidth=0.88)
    axes[0].set_title(f"NASA SMAP/MSL: {len(ends)} labelled anomalies", fontsize=9)
    axes[1].hist(nab_pos, bins=np.linspace(0, 1, 11), color=fs.ACCENT, rwidth=0.88)
    axes[1].set_title(f"NAB: {len(nab_pos)} anomaly windows", fontsize=9)
    for ax in axes:
        ax.set_xlabel("Relative position of anomaly end in series")
    axes[0].set_ylabel("Anomalies")
    f.tight_layout(w_pad=2)
    fs.save(f, "guide", "position")


def main(argv):
    fs.setup()
    todo = argv or list(FIGS)
    for slug in todo:
        try:
            FIGS[slug]()
            print(f"ok    {slug}")
        except Exception as exc:  # keep going; missing data is expected for some sources
            print(f"skip  {slug}: {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main(sys.argv[1:])
