---
title: Application Server Dataset (ASD)
short: ASD
summary: Multivariate metrics from 12 application servers of a large Internet company, released with InterFusion together with per-anomaly lists of the metrics involved.
domain: IT operations
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2021
size: "12 server entities (omi-1 to omi-12), each with a train and a test split"
channels: "19 metrics per server"
sampling: "5 minutes"
anomaly_types: "Operational incidents on application servers, typically affecting a subset of metrics"
labels: "Point-wise test labels plus interpretation labels (which metrics are anomalous in each segment)"
anomaly_rate: "Low single-digit percent of test points"
license: "MIT (repository)"
released: "2021, with InterFusion (KDD 2021)"
source: https://github.com/zhhlee/InterFusion
paper: https://dl.acm.org/doi/10.1145/3447548.3467075
---

# Application Server Dataset (ASD)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Multivariate metrics from 12 application servers of a large Internet company, released with InterFusion together with per-anomaly lists of the metrics involved.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | IT operations |
| Modality | Multivariate |
| Size | 12 server entities (omi-1 to omi-12), each with a train and a test split |
| Channels | 19 metrics per server |
| Sampling | 5 minutes |
| Anomaly types | Operational incidents on application servers, typically affecting a subset of metrics |
| Labels | Point-wise test labels plus interpretation labels (which metrics are anomalous in each segment) |
| Anomaly rate | Low single-digit percent of test points |
| License | MIT (repository) |
| Released | 2021, with InterFusion (KDD 2021) |
| Links | [Source](https://github.com/zhhlee/InterFusion) · [Paper](https://dl.acm.org/doi/10.1145/3447548.3467075) |

</div>
<!-- END:facts -->

!!! warning "Files are Python pickles"
    The processed data in the repository is stored as `.pkl` files. Unpickling executes code, so load them only in an isolated environment, or convert them once in a sandbox to `.npy` or `.csv`. For this reason this site does not render a preview of ASD.

## Origin and collection

ASD was collected by the NetMan group at Tsinghua University and a large Internet company and published with **InterFusion** (Li et al., KDD 2021), a hierarchical VAE that both detects anomalies and points to the metrics responsible. Each entity is one application server, monitored through 19 metrics such as CPU, memory, network and application-level counters, sampled every five minutes.

## Anomalies and labels

Labels were provided by operators. Besides point-wise test labels, the dataset includes **interpretation labels**: for each anomalous segment, the list of metrics that operators considered abnormal. This makes ASD one of few public sets for evaluating anomaly *interpretation* alongside detection; SMD offers the same structure.

## Format and access

`data/processed/omi-<k>_{train,test,test_label}.pkl` and `data/interpretation_label/omi-<k>.txt`. The same folder also contains a subset of SMD machines in identical format, used in the InterFusion experiments.

## Known issues

- Only 12 entities; per-entity results vary strongly, so report per-entity scores or the spread, not only the mean.
- As with SMD, point-adjusted F1 inflates results; prefer range-aware or threshold-free metrics.

## Citation

```bibtex
@inproceedings{li2021interfusion,
  title     = {Multivariate Time Series Anomaly Detection and Interpretation using Hierarchical Inter-Metric and Temporal Embedding},
  author    = {Li, Zhihan and Zhao, Youjian and Han, Jiaqi and Su, Ya and Jiao, Rui and Wen, Xidao and Pei, Dan},
  booktitle = {Proceedings of the 27th ACM SIGKDD Conference on Knowledge Discovery \& Data Mining},
  pages     = {3220--3230},
  year      = {2021},
  doi       = {10.1145/3447548.3467075}
}
```
