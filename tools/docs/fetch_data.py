"""Fetch the openly hosted data used by figures.py.

Only public GitHub repositories are used. Each is cloned blobless with a sparse
checkout of the files the figures need, into $TSAD_DATA (default: .data/ at
the repository root, which is git-ignored). Archives are unpacked into
$TSAD_DATA/extract/.

    python tools/docs/fetch_data.py

Datasets hosted on Zenodo, UCI, PhysioNet, Kaggle and similar portals are not
fetched; their pages use diagrams instead of data previews.
"""

from __future__ import annotations

import os
import subprocess
import zipfile
from pathlib import Path

DATA = Path(os.environ.get("TSAD_DATA", Path(__file__).resolve().parents[2] / ".data"))

# repository -> sparse-checkout patterns (empty list = whole repository)
SOURCES: dict[str, list[str]] = {
    "MarkusThill/MGAB": ["/1.csv", "/2.csv", "/README.md"],
    "NetManAIOps/KPI-Anomaly-Detection": ["/Preliminary_dataset/train.csv", "/README.md"],
    "NetManAIOps/OmniAnomaly": [
        "/ServerMachineDataset/test_label/*",
        "/ServerMachineDataset/test/machine-1-1.txt",
        "/ServerMachineDataset/train/machine-1-1.txt",
        "/ServerMachineDataset/interpretation_label/machine-1-1.txt",
    ],
    "PLAN-Lab/mTSBench": ["/Datasets/*", "/README.md"],
    "TheDatumOrg/TSB-AD": ["/Datasets/*"],
    "TheDatumOrg/TSB-UAD": ["/data/*"],
    "eBay/RANSynCoders": ["/data/*"],
    "exathlonbenchmark/exathlon": [
        "/README.md",
        "/data/raw/app1/1_2_100000_68.zip",
        "/data/raw/ground_truth.zip",
    ],
    "icsdataset/hai": ["/hai-21.03/test1.csv.gz", "/README.md"],
    "khundman/telemanom": ["/labeled_anomalies.csv", "/README.md"],
    "kplabs-pl/ESA-ADB": ["/data/*", "/README.md"],
    "microsoft/cloud-monitoring-dataset": ["/data/*", "/README.md"],
    "numenta/NAB": ["/data/*", "/labels/*"],
    "petrobras/3W": ["/dataset/README.md", "/dataset/1/WELL-00001_20140124083303.parquet"],
    "samy101/lead-dataset": ["/data/*", "/README.md"],
    "waico/SKAB": ["/data/*"],
}


def run(*args: str, cwd: Path | None = None) -> str:
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout


def clone(repo: str, patterns: list[str]) -> Path:
    dest = DATA / repo.replace("/", "_")
    if not dest.exists():
        run("git", "clone", "--filter=blob:none", "--no-checkout", "--depth=1",
            f"https://github.com/{repo}.git", str(dest))
        if patterns:
            run("git", "sparse-checkout", "set", "--no-cone", *patterns, cwd=dest)
        run("git", "checkout", cwd=dest)
    return dest


def main() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    extract = DATA / "extract"
    for repo, patterns in SOURCES.items():
        print(f"fetch  {repo}")
        clone(repo, patterns)

    # LEAD: one zip with the sample of 200 buildings.
    lead = extract / "lead"
    lead.mkdir(parents=True, exist_ok=True)
    zipfile.ZipFile(DATA / "samy101_lead-dataset" / "data" / "lead1.0-small.zip").extractall(lead)

    # Exathlon: ground truth and one trace.
    ex = extract / "exathlon"
    ex.mkdir(parents=True, exist_ok=True)
    root = DATA / "exathlonbenchmark_exathlon" / "data" / "raw"
    zipfile.ZipFile(root / "ground_truth.zip").extractall(ex / "data" / "raw")
    zipfile.ZipFile(root / "app1" / "1_2_100000_68.zip").extractall(ex)

    # 3W: the file list is enough for the composition figure.
    names = run("git", "ls-tree", "-r", "--name-only", "HEAD", "dataset", cwd=DATA / "petrobras_3W")
    (extract / "3w_files.txt").write_text(
        "\n".join(n for n in names.split() if n.endswith(".parquet")) + "\n"
    )
    print(f"done   data in {DATA}")


if __name__ == "__main__":
    main()
