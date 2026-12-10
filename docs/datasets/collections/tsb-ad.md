---
title: TSB-AD
short: TSB-AD
summary: A curated benchmark of 1,070 univariate and multivariate series from 40 sources, filtered for label quality and evaluated with VUS-PR across 40 detectors.
domain: Benchmark collection
modality: Univariate & multivariate
provenance: Mixed
access: Open
caveat: false
year: 2024
size: "TSB-AD-U: 870 series from 23 sources; TSB-AD-M: 200 series from 17 sources"
channels: "1 (U); 2 to 200+ (M)"
sampling: "Source-dependent"
anomaly_types: "Inherited from sources; screened for trivial or mislabelled cases"
labels: "Point-wise Label column; file name encodes the train/test split point and first anomaly position"
anomaly_rate: "Source-dependent; curated to avoid extreme densities"
license: "Apache 2.0 (code); per-source data terms"
released: "2024 (NeurIPS Datasets and Benchmarks)"
source: https://github.com/TheDatumOrg/TSB-AD
paper: https://openreview.net/forum?id=R6kJtWsTGy
---

# TSB-AD

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate & multivariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">A curated benchmark of 1,070 univariate and multivariate series from 40 sources, filtered for label quality and evaluated with VUS-PR across 40 detectors.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Benchmark collection |
| Modality | Univariate & multivariate |
| Size | TSB-AD-U: 870 series from 23 sources; TSB-AD-M: 200 series from 17 sources |
| Channels | 1 (U); 2 to 200+ (M) |
| Sampling | Source-dependent |
| Anomaly types | Inherited from sources; screened for trivial or mislabelled cases |
| Labels | Point-wise Label column; file name encodes the train/test split point and first anomaly position |
| Anomaly rate | Source-dependent; curated to avoid extreme densities |
| License | Apache 2.0 (code); per-source data terms |
| Released | 2024 (NeurIPS Datasets and Benchmarks) |
| Links | [Source](https://github.com/TheDatumOrg/TSB-AD) · [Paper](https://openreview.net/forum?id=R6kJtWsTGy) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Composition of TSB-AD-U and TSB-AD-M by source dataset](../../assets/figures/tsb-ad/composition.png)
  <figcaption>Series per source dataset in TSB-AD-U and TSB-AD-M, counted from the file lists in <code>Datasets/File_List/</code>.</figcaption>
</figure>

## Origin and collection

TSB-AD ("The Elephant in the Room", Liu and Paparrizos, NeurIPS 2024) responds to the benchmark-quality critique directly. Starting from a large pool of public datasets, the authors removed series with label problems, trivial anomalies or unrealistic anomaly ratios, kept a balanced set of sources, and split the result into tuning and evaluation subsets. They then evaluated 40 detectors with **VUS-PR** as the primary measure and released everything as a Python package (`pip install TSB-AD`).

## Anomalies and labels

Each file has the data columns and a `Label` column. File names follow the pattern `<id>_<source>_id_<k>_<domain>_tr_<train end>_1st_<first anomaly>.csv`, so the training prefix and the first anomaly position are explicit.

<figure markdown="span">
  ![Example TSB-AD-U file with split point and labels](../../assets/figures/tsb-ad/example.png)
  <figcaption>The first file of TSB-AD-U (from NAB). The dashed line is the train/test split encoded in the file name.</figcaption>
</figure>

## Format and access

The repository holds the file lists and two sample files; the full data is downloaded from the link in the README. Evaluation code, detectors and the leaderboard are part of the package.

## Known issues

- Curation reduces but does not remove member-dataset issues; the excluded series are documented in the paper.
- Comparisons to older papers that used the unfiltered sources are not like-for-like.

## Citation

```bibtex
@inproceedings{liu2024elephant,
  title     = {The Elephant in the Room: Towards A Reliable Time-Series Anomaly Detection Benchmark},
  author    = {Liu, Qinghua and Paparrizos, John},
  booktitle = {Advances in Neural Information Processing Systems (Datasets and Benchmarks Track)},
  year      = {2024}
}
```
