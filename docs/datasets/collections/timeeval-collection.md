---
title: TimeEval Dataset Collection
short: TimeEval Collection
summary: The dataset inventory behind the TimeEval evaluation study, with metadata for 1,354 univariate and multivariate series in 24 collections and download pointers for those that cannot be redistributed.
domain: Benchmark collection
modality: Univariate & multivariate
provenance: Mixed
access: Open
caveat: false
year: 2022
size: "1,354 datasets in 24 collections (a subset was used in the evaluation paper)"
channels: "Collection-dependent"
sampling: "Collection-dependent"
anomaly_types: "Inherited from the collections (real and synthetic)"
labels: "Converted to a common CSV format with an is_anomaly column"
anomaly_rate: "Collection-dependent; metadata table lists contamination per dataset"
license: "Per collection; some (IOPS, SSA, Yahoo S5) cannot be redistributed"
released: "2022 (PVLDB evaluation study)"
source: https://timeeval.github.io/evaluation-paper/notebooks/Datasets.html
paper: https://doi.org/10.14778/3538598.3538602
code: https://github.com/TimeEval/TimeEval
---

# TimeEval Dataset Collection

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate & multivariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">The dataset inventory behind the TimeEval evaluation study, with metadata for 1,354 univariate and multivariate series in 24 collections and download pointers for those that cannot be redistributed.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Benchmark collection |
| Modality | Univariate & multivariate |
| Size | 1,354 datasets in 24 collections (a subset was used in the evaluation paper) |
| Channels | Collection-dependent |
| Sampling | Collection-dependent |
| Anomaly types | Inherited from the collections (real and synthetic) |
| Labels | Converted to a common CSV format with an is_anomaly column |
| Anomaly rate | Collection-dependent; metadata table lists contamination per dataset |
| License | Per collection; some (IOPS, SSA, Yahoo S5) cannot be redistributed |
| Released | 2022 (PVLDB evaluation study) |
| Links | [Source](https://timeeval.github.io/evaluation-paper/notebooks/Datasets.html) · [Paper](https://doi.org/10.14778/3538598.3538602) · [Code](https://github.com/TimeEval/TimeEval) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    This entry is an inventory and metadata reference rather than a single dataset. See the member pages (for example [NAB](nab.md), [SMD](../it-operations/smd.md) or [GutenTAG](gutentag.md)) for data previews.

```mermaid
flowchart LR
  C["24 collections<br/>CalIt2 · Daphnet · Dodgers · Exathlon · GHL · Genesis ·<br/>GutenTAG · IOPS · KDD-TSAD · Kitsune · LTDB · MGAB ·<br/>MITDB · Metro · NAB · NASA-MSL · NASA-SMAP · NormA ·<br/>OPPORTUNITY · Occupancy · SMD · SSA · SVDB · WebscopeS5"] --> F["Common format<br/>timestamp, values…, is_anomaly"]
  F --> T["TimeEval toolkit<br/>71 algorithms"]
```

## Origin and collection

Sebastian Schmidl, Phillip Wenig and Thorsten Papenbrock (Hasso Plattner Institute) assembled the collection for "Anomaly Detection in Time Series: A Comprehensive Evaluation" (PVLDB 2022), which compared 71 detectors. The datasets page documents every series with length, dimensionality, contamination, number of anomalies and anomaly lengths, and notes which ones were excluded from the analysis.

## Anomalies and labels

All series were converted to one CSV schema with an `is_anomaly` column. Labels and their quality are those of the sources; the page flags known issues such as the GutenTAG random-walk artefact and datasets without anomalies.

## Format and access

Most collections can be downloaded preprocessed from the TimeEval website; for IOPS, SSA, Yahoo S5, SWaT and WADI only source pointers are given because of their licences.

## Known issues

- The collection mixes high- and low-quality datasets; the metadata table is the place to filter (for example by contamination or anomaly length).
- Use the same exclusions as the paper when comparing to its results.

## Citation

```bibtex
@article{schmidl2022anomaly,
  title   = {Anomaly Detection in Time Series: A Comprehensive Evaluation},
  author  = {Schmidl, Sebastian and Wenig, Phillip and Papenbrock, Thorsten},
  journal = {Proceedings of the VLDB Endowment},
  volume  = {15},
  number  = {9},
  pages   = {1779--1797},
  year    = {2022},
  doi     = {10.14778/3538598.3538602}
}
```
