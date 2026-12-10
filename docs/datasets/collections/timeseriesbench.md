---
title: TimeSeriesBench / EasyTSAD
short: TimeSeriesBench / EasyTSAD
summary: An industrial-grade univariate TSAD benchmark and toolkit that evaluates detectors in per-series, all-in-one and zero-shot settings, released with a new production network-equipment KPI dataset (NEK).
domain: Benchmark collection (univariate, AIOps)
modality: Univariate
provenance: Mixed
access: Open
caveat: false
year: 2024
size: "Public univariate collections (AIOps KPI, WSD, Yahoo, NAB, UCR, TODS-generated synthetic data) plus the new NEK industrial dataset"
channels: "1"
sampling: "Source-dependent"
anomaly_types: "Operational KPI anomalies (NEK, WSD) and inherited types"
labels: "Source labels; NEK collected from a production environment"
anomaly_rate: "Source-dependent"
license: "See repository"
released: "2024 (arXiv); EasyTSAD on PyPI"
source: https://github.com/CSTCloudOps/EasyTSAD
paper: https://arxiv.org/abs/2402.10802
---

# TimeSeriesBench / EasyTSAD

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">An industrial-grade univariate TSAD benchmark and toolkit that evaluates detectors in per-series, all-in-one and zero-shot settings, released with a new production network-equipment KPI dataset (NEK).</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Benchmark collection (univariate, AIOps) |
| Modality | Univariate |
| Size | Public univariate collections (AIOps KPI, WSD, Yahoo, NAB, UCR, TODS-generated synthetic data) plus the new NEK industrial dataset |
| Channels | 1 |
| Sampling | Source-dependent |
| Anomaly types | Operational KPI anomalies (NEK, WSD) and inherited types |
| Labels | Source labels; NEK collected from a production environment |
| Anomaly rate | Source-dependent |
| License | See repository |
| Released | 2024 (arXiv); EasyTSAD on PyPI |
| Links | [Source](https://github.com/CSTCloudOps/EasyTSAD) · [Paper](https://arxiv.org/abs/2402.10802) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    Datasets are downloaded through the toolkit from external storage. No preview figure has been generated.

```mermaid
flowchart LR
  S1["Single-series:<br/>one model per KPI"] --> E["EasyTSAD<br/>evaluation protocols"]
  S2["All-in-one:<br/>one model for all KPIs"] --> E
  S3["Zero-shot:<br/>unseen KPIs"] --> E
  E --> M["Point / event / VUS metrics<br/>with and without adjustment"]
```

## Origin and collection

TimeSeriesBench was developed by Haotian Si, Changhua Pei and colleagues (Computer Network Information Center, CAS; Tsinghua; Nankai). It argues that production AIOps needs detectors that scale across thousands of KPIs and handle KPIs that appear after deployment, so it evaluates the "all-in-one" (one model for many series) and "zero-shot" settings next to the usual one-model-per-series setup, across more than 168 evaluation configurations. EasyTSAD is the accompanying toolkit.

## Anomalies and labels

Besides public collections, including the web-service KPI dataset **WSD** from Zhang et al. (2022), which also appears in TSB-AD, the benchmark releases a new production dataset, **NEK** (Network Equipment KPI).

## Format and access

`pip install EasyTSAD`; datasets are fetched with the toolkit. Protocols include point-wise, event-wise, point-adjusted and VUS-based metrics.

## Known issues

- Mixing protocols with and without point adjustment in one table is easy; check which one a result uses.

## Citation

```bibtex
@misc{si2024timeseriesbench,
  title         = {{TimeSeriesBench}: An Industrial-Grade Benchmark for Time Series Anomaly Detection Models},
  author        = {Si, Haotian and Li, Jianhui and Pei, Changhua and Cui, Hang and Yang, Jingwen and Sun, Yongqian and Zhang, Shenglin and Li, Jingjing and Zhang, Haiming and Han, Jing and Pei, Dan and Xie, Gaogang},
  year          = {2024},
  eprint        = {2402.10802},
  archivePrefix = {arXiv}
}
```
