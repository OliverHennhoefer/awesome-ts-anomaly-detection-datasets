---
title: "TAB: Time Series Anomaly Detection Benchmark"
short: TAB
summary: A unified benchmark and leaderboard covering 29 multivariate datasets and 1,635 univariate series, evaluating statistical, machine-learning, deep, LLM-based and foundation-model detectors under one pipeline.
domain: Benchmark collection
modality: Univariate & multivariate
provenance: Mixed
access: Open
caveat: false
year: 2025
size: "29 multivariate datasets (220 series) and 1,635 univariate series from 15 datasets"
channels: "Source-dependent"
sampling: "Source-dependent"
anomaly_types: "Inherited from sources; analysis by point vs. subsequence anomaly types"
labels: "Point-wise labels from the sources"
anomaly_rate: "Source-dependent"
license: "See repository"
released: "2025 (PVLDB)"
source: https://github.com/decisionintelligence/TAB
paper: https://www.vldb.org/pvldb/vol18/p2775-hu.pdf
---

# TAB: Time Series Anomaly Detection Benchmark

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate & multivariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">A unified benchmark and leaderboard covering 29 multivariate datasets and 1,635 univariate series, evaluating statistical, machine-learning, deep, LLM-based and foundation-model detectors under one pipeline.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Benchmark collection |
| Modality | Univariate & multivariate |
| Size | 29 multivariate datasets (220 series) and 1,635 univariate series from 15 datasets |
| Channels | Source-dependent |
| Sampling | Source-dependent |
| Anomaly types | Inherited from sources; analysis by point vs. subsequence anomaly types |
| Labels | Point-wise labels from the sources |
| Anomaly rate | Source-dependent |
| License | See repository |
| Released | 2025 (PVLDB) |
| Links | [Source](https://github.com/decisionintelligence/TAB) · [Paper](https://www.vldb.org/pvldb/vol18/p2775-hu.pdf) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    TAB distributes its data through download links in the repository README rather than in the repository itself. No preview figure has been generated.

```mermaid
flowchart LR
  D["29 multivariate datasets<br/>+ 1,635 univariate series"] --> P["Unified pipeline<br/>(splits, normalisation, thresholds)"]
  M["~40+ methods<br/>statistical · ML · deep ·<br/>LLM-based · foundation models"] --> P
  P --> E["Zero-, few- and full-shot<br/>label- and score-based metrics"]
  E --> L["Leaderboard"]
```

## Origin and collection

TAB was developed by Bin Yang's group at East China Normal University with Aalborg University and Huawei Cloud. It extends the authors' TFB forecasting benchmark to anomaly detection, with the explicit goal of comparing classic methods and recent LLM-based and pre-trained time-series foundation models under identical conditions.

## Anomalies and labels

Labels come from the source datasets. The paper analyses results by anomaly type and finds, among other things, that global point anomalies are easiest, mixed anomalies hardest, and that foundation models still lag behind well-tuned classic methods.

## Format and access

Clone the repository and follow the README to download the prepared data. The leaderboard and configurations are included.

## Known issues

- Inherits member-dataset problems; check which members drive a ranking.
- As a recent benchmark, independent replication is limited.

## Citation

```bibtex
@article{qiu2025tab,
  title   = {{TAB}: Unified Benchmarking of Time Series Anomaly Detection Methods},
  author  = {Qiu, Xiangfei and Li, Zhe and Qiu, Wanghui and Hu, Shiyan and Zhou, Lekui and Wu, Xingjian and Li, Zhengyu and Guo, Chenjuan and Zhou, Aoying and Sheng, Zhenli and Hu, Jilin and Jensen, Christian S. and Yang, Bin},
  journal = {Proceedings of the VLDB Endowment},
  volume  = {18},
  number  = {9},
  pages   = {2775--2789},
  year    = {2025},
  doi     = {10.14778/3746405.3746407}
}
```
