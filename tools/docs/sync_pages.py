"""Keep generated parts of the documentation in sync with dataset front matter.

Each dataset page under docs/datasets/<section>/<slug>.md carries a YAML front
matter block with structured metadata. This script is the single place that
turns that metadata into:

* the tag row and "At a glance" fact table at the top of every dataset page,
* the per-section overview tables (docs/datasets/<section>/index.md),
* the full comparison table (docs/guide/comparison.md),
* the catalogue charts on the landing page (docs/assets/figures/catalog/),
* the navigation block in zensical.toml.

Generated regions are delimited by `<!-- BEGIN:name -->` / `<!-- END:name -->`
markers; everything outside them is hand-written and left untouched.

Usage:
    python tools/docs/sync_pages.py          # rewrite generated regions
    python tools/docs/sync_pages.py --check  # exit 1 if anything is out of date
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
DATASETS = DOCS / "datasets"

SECTIONS = [
    ("univariate", "Univariate"),
    ("it-operations", "IT operations and cloud"),
    ("security", "Network and cyber-physical security"),
    ("industrial", "Industrial, energy and process control"),
    ("machinery", "Rotating machinery and mechanical faults"),
    ("water-environment", "Water and environmental monitoring"),
    ("space-physics", "Space, physics and other domains"),
    ("collections", "Benchmark collections"),
    ("related", "Related datasets"),
]
SECTION_TITLE = dict(SECTIONS)

GUIDE = [
    ("Benchmark quality", "guide/benchmark-quality.md"),
    ("Evaluation pitfalls", "guide/evaluation.md"),
    ("Comparison table", "guide/comparison.md"),
    ("Choosing a dataset", "guide/choosing.md"),
    ("Data hubs and catalogs", "guide/data-hubs.md"),
    ("About and contributing", "guide/about.md"),
]

PROVENANCE = ["Real", "Induced", "Simulated", "Synthetic", "Mixed", "Unlabeled", "Unspecified"]
ACCESS = ["Open", "Gated", "Login", "Request"]

REQUIRED = ["title", "short", "summary", "domain", "modality", "provenance", "access", "source"]

FACT_ROWS = [
    ("domain", "Domain"),
    ("modality", "Modality"),
    ("size", "Size"),
    ("channels", "Channels"),
    ("sampling", "Sampling"),
    ("anomaly_types", "Anomaly types"),
    ("labels", "Labels"),
    ("anomaly_rate", "Anomaly rate"),
    ("license", "License"),
    ("released", "Released"),
]


def read_page(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError(f"{path}: missing front matter")
    meta = yaml.safe_load(m.group(1)) or {}
    return meta, text


def replace_block(text: str, name: str, body: str, path: Path) -> str:
    pat = re.compile(rf"(<!-- BEGIN:{name} -->\n).*?(<!-- END:{name} -->)", re.S)
    if not pat.search(text):
        raise ValueError(f"{path}: missing <!-- BEGIN:{name} --> block")
    return pat.sub(lambda m: m.group(1) + body.rstrip() + "\n" + m.group(2), text)


def rel(from_page: Path, to: Path) -> str:
    import os

    return os.path.relpath(to, from_page.parent).replace(os.sep, "/")


def tag(text: str, kind: str = "") -> str:
    cls = f"ds-tag ds-tag--{kind}" if kind else "ds-tag"
    return f'<span class="{cls}">{text}</span>'


def access_label(a: str) -> str:
    return {
        "Open": "Open access",
        "Gated": "Gated download",
        "Login": "Login required",
        "Request": "On request",
    }.get(a, a)


def provenance_label(p: str) -> str:
    return {
        "Real": "Real anomalies",
        "Induced": "Induced anomalies",
        "Simulated": "Simulated anomalies",
        "Synthetic": "Synthetic anomalies",
        "Mixed": "Mixed anomalies",
        "Unlabeled": "Unlabeled",
        "Unspecified": "Unspecified labels",
    }.get(p, p)


def facts_block(meta: dict) -> str:
    tags = [
        tag(meta["modality"]),
        tag(provenance_label(meta["provenance"]), meta["provenance"].lower()),
        tag(access_label(meta["access"]), "access-" + meta["access"].lower()),
    ]
    if meta.get("caveat"):
        tags.append(tag("Benchmark caveat", "caveat"))
    out = ['<div class="ds-tags">' + " ".join(tags) + "</div>", ""]
    out.append(f'<p class="ds-lede">{meta["summary"]}</p>')
    out.append("")
    out.append('<div class="ds-facts" markdown>')
    out.append("")
    out.append("| At a glance | |")
    out.append("| --- | --- |")
    for key, label in FACT_ROWS:
        if meta.get(key):
            out.append(f"| {label} | {meta[key]} |")
    links = [f"[Source]({meta['source']})"]
    for key, label in [("paper", "Paper"), ("code", "Code")]:
        if meta.get(key):
            links.append(f"[{label}]({meta[key]})")
    out.append(f"| Links | {' · '.join(links)} |")
    out.append("")
    out.append("</div>")
    return "\n".join(out)


def collect() -> list[dict]:
    pages = []
    errors = []
    for folder, _ in SECTIONS:
        for path in sorted((DATASETS / folder).glob("*.md")):
            if path.name == "index.md":
                continue
            meta, text = read_page(path)
            missing = [k for k in REQUIRED if not meta.get(k)]
            if missing:
                errors.append(f"{path.relative_to(ROOT)}: missing {', '.join(missing)}")
            if meta.get("provenance") not in PROVENANCE:
                errors.append(f"{path.relative_to(ROOT)}: provenance must be one of {PROVENANCE}")
            if meta.get("access") not in ACCESS:
                errors.append(f"{path.relative_to(ROOT)}: access must be one of {ACCESS}")
            meta["_path"] = path
            meta["_section"] = folder
            meta["_text"] = text
            pages.append(meta)
    if errors:
        raise SystemExit("\n".join(errors))
    return pages


def row(meta: dict, from_page: Path) -> str:
    link = f"[{meta['short']}]({rel(from_page, meta['_path'])})"
    caveat = "Yes" if meta.get("caveat") else "—"
    return (
        f"| {link} | {meta['domain']} | {meta['modality']} | {meta['provenance']} | "
        f"{meta['access']} | {caveat} |"
    )


TABLE_HEAD = "| Dataset | Domain | Modality | Anomalies | Access | Caveat |\n| --- | --- | --- | --- | --- | --- |"


def section_table(pages: list[dict], folder: str) -> str:
    index = DATASETS / folder / "index.md"
    rows = [row(m, index) for m in sorted(pages, key=lambda m: m["short"].lower()) if m["_section"] == folder]
    return TABLE_HEAD + "\n" + "\n".join(rows)


def comparison_table(pages: list[dict]) -> str:
    page = DOCS / "guide" / "comparison.md"
    head = (
        "| Dataset | Section | Domain | Modality | Anomalies | Access | Caveat |\n"
        "| --- | --- | --- | --- | --- | --- | --- |"
    )
    rows = []
    for folder, title in SECTIONS:
        for m in sorted((m for m in pages if m["_section"] == folder), key=lambda m: m["short"].lower()):
            link = f"[{m['short']}]({rel(page, m['_path'])})"
            caveat = "Yes" if m.get("caveat") else "—"
            rows.append(
                f"| {link} | {title} | {m['domain']} | {m['modality']} | {m['provenance']} | {m['access']} | {caveat} |"
            )
    return head + "\n" + "\n".join(rows)


def stats_block(pages: list[dict]) -> str:
    stats = [
        (len(pages), "datasets and suites"),
        (len({m["_section"] for m in pages}), "domain sections"),
        (sum(m["access"] == "Open" for m in pages), "openly downloadable"),
        (sum(bool(m.get("caveat")) for m in pages), "with documented caveats"),
    ]
    items = "\n".join(f'  <div class="ds-stat"><strong>{n}</strong><span>{t}</span></div>' for n, t in stats)
    return f'<div class="ds-stats">\n{items}\n</div>'


def caveat_table(pages: list[dict]) -> str:
    """Datasets flagged with a caveat, with the first known issue of each page."""
    page = DOCS / "guide" / "benchmark-quality.md"
    head = "| Dataset | Section | Main documented issue |\n| --- | --- | --- |"
    rows = []
    titles = dict(SECTIONS)
    for m in sorted((m for m in pages if m.get("caveat")), key=lambda m: m["short"].lower()):
        issues = m["_text"].split("## Known issues", 1)[-1]
        first = re.search(r"^- \*\*(.+?)\*\*", issues, re.M)
        issue = first.group(1).rstrip(".") if first else "See page"
        link = f"[{m['short']}]({rel(page, m['_path'])})"
        rows.append(f"| {link} | {titles[m['_section']]} | {issue} |")
    return head + "\n" + "\n".join(rows)


def nav_block(pages: list[dict]) -> str:
    def q(s: str) -> str:
        return '"' + s.replace('"', '\\"') + '"'

    lines = ["nav = ["]
    lines.append('  { "Home" = "index.md" },')
    lines.append('  { "Guide" = [')
    for title, path in GUIDE:
        lines.append(f"    {{ {q(title)} = {q(path)} }},")
    lines.append("  ] },")
    lines.append('  { "Datasets" = [')
    lines.append('    "datasets/index.md",')
    for folder, title in SECTIONS:
        lines.append(f"    {{ {q(title)} = [")
        lines.append(f'      "datasets/{folder}/index.md",')
        for m in sorted((m for m in pages if m["_section"] == folder), key=lambda m: m["short"].lower()):
            p = m["_path"].relative_to(DOCS).as_posix()
            lines.append(f"      {{ {q(m['short'])} = {q(p)} }},")
        lines.append("    ] },")
    lines.append("  ] },")
    lines.append("]")
    return "\n".join(lines)


def catalog_figures(pages: list[dict]) -> None:
    sys.path.insert(0, str(Path(__file__).parent))
    import figstyle as fs
    import matplotlib.pyplot as plt
    import numpy as np

    fs.setup()
    # Datasets per section, stacked by anomaly provenance.
    prov_order = ["Real", "Induced", "Simulated", "Synthetic", "Mixed", "Unlabeled", "Unspecified"]
    colors = {
        "Real": fs.ACCENT,
        "Induced": fs.ACCENT_2,
        "Simulated": "#f2a600",
        "Synthetic": fs.ACCENT_3,
        "Mixed": "#6a4ce2",
        "Unlabeled": "#b8bcc4",
        "Unspecified": "#dfe1e5",
    }
    secs = [s for s in SECTIONS]
    f, ax = plt.subplots(figsize=(fs.CATALOG_WIDTH, 3.9))
    y = np.arange(len(secs))[::-1]
    left = np.zeros(len(secs))
    for p in prov_order:
        vals = np.array([sum(1 for m in pages if m["_section"] == s and m["provenance"] == p) for s, _ in secs])
        if vals.sum() == 0:
            continue
        ax.barh(y, vals, left=left, color=colors[p], height=0.62, label=p, edgecolor="white", linewidth=1.2)
        left += vals
    for yi, v in zip(y, left):
        ax.text(v + 0.15, yi, f"{int(v)}", va="center", fontsize=8, color=fs.MUTED)
    ax.set_yticks(y, [t for _, t in secs])
    ax.tick_params(axis="y", length=0)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x")
    ax.set_axisbelow(True)  # keep grid lines from reading as segment boundaries
    ax.set_xlabel("Datasets")
    ax.set_title(f"{len(pages)} datasets by section and anomaly provenance")
    ax.xaxis.set_major_locator(plt.MultipleLocator(2))
    f.tight_layout()
    f.legend(
        *ax.get_legend_handles_labels(),
        loc="upper center",
        bbox_to_anchor=(0.5, 0.0),
        ncols=7,
        frameon=False,
        fontsize=8,
        handlelength=1.0,
        handleheight=1.0,
        columnspacing=1.4,
    )
    fs.save(f, "catalog", "sections", dpi=fs.CATALOG_DPI)

    # Access and caveat summary as two small bar groups.
    f, axes = plt.subplots(1, 2, figsize=(fs.CATALOG_WIDTH, 1.9))
    acc = Counter(m["access"] for m in pages)
    labels = [a for a in ACCESS if acc.get(a)]
    fs.hbar(axes[0], [access_label(a) for a in labels], [acc[a] for a in labels])
    axes[0].set_title("Access", fontsize=9.5)
    cav = Counter("With documented caveat" if m.get("caveat") else "No caveat listed" for m in pages)
    fs.hbar(axes[1], list(cav), list(cav.values()))
    axes[1].set_title("Benchmark caveats", fontsize=9.5)
    f.tight_layout(w_pad=3)
    fs.save(f, "catalog", "access", dpi=fs.CATALOG_DPI)

    # Release timeline.
    years = [int(str(m["year"])) for m in pages if m.get("year")]
    if years:
        f, ax = plt.subplots(figsize=(fs.CATALOG_WIDTH, 2.3))
        c = Counter(years)
        xs = np.arange(min(years), max(years) + 1)
        ax.bar(xs, [c.get(x, 0) for x in xs], color=fs.ACCENT, width=0.7)
        ax.set_xticks([x for x in xs if x % 5 == 0])
        ax.set_ylabel("Datasets")
        ax.set_title("First public release year of the listed datasets")
        ax.yaxis.set_major_locator(plt.MultipleLocator(2))
        f.tight_layout()
        fs.save(f, "catalog", "years", dpi=fs.CATALOG_DPI)


def main(check: bool = False) -> int:
    pages = collect()
    changed: list[Path] = []

    def write(path: Path, new: str, old: str) -> None:
        if new != old:
            changed.append(path)
            if not check:
                path.write_text(new, encoding="utf-8")

    for m in pages:
        new = replace_block(m["_text"], "facts", facts_block(m), m["_path"])
        write(m["_path"], new, m["_text"])

    for folder, _ in SECTIONS:
        p = DATASETS / folder / "index.md"
        old = p.read_text(encoding="utf-8")
        write(p, replace_block(old, "table", section_table(pages, folder), p), old)

    p = DOCS / "guide" / "comparison.md"
    old = p.read_text(encoding="utf-8")
    write(p, replace_block(old, "table", comparison_table(pages), p), old)

    p = DOCS / "index.md"
    old = p.read_text(encoding="utf-8")
    write(p, replace_block(old, "stats", stats_block(pages), p), old)

    p = DOCS / "guide" / "benchmark-quality.md"
    old = p.read_text(encoding="utf-8")
    write(p, replace_block(old, "caveats", caveat_table(pages), p), old)

    p = ROOT / "zensical.toml"
    old = p.read_text(encoding="utf-8")
    new = re.sub(
        r"(# BEGIN:nav[^\n]*\n).*?(# END:nav)",
        lambda mm: mm.group(1) + nav_block(pages) + "\n" + mm.group(2),
        old,
        flags=re.S,
    )
    write(p, new, old)

    if not check:
        catalog_figures(pages)

    if changed:
        verb = "out of date" if check else "updated"
        for c in changed:
            print(f"{verb}: {c.relative_to(ROOT)}")
        return 1 if check else 0
    print(f"{len(pages)} dataset pages in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main(check="--check" in sys.argv))
