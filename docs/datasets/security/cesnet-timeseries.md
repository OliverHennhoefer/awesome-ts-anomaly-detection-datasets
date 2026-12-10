---
title: CESNET-TimeSeries24 and CESNET-TimeSeries26
short: CESNET-TimeSeries24 / 26
summary: Large-scale ISP traffic statistics from the Czech national research network CESNET3, aggregated per IP address, institution and subnet, for forecasting, drift and unsupervised anomaly detection.
domain: Network traffic (ISP)
modality: Multivariate
provenance: Unlabeled
access: Open
caveat: true
year: 2024
size: "TS24: 40 weeks, ~275 k IP addresses; TS26: ~996 days, 278,466 IPs, 285 institutions, 566 subnets, plus one subnet over ~4.5 years"
channels: "Per entity: flow, packet and byte counts, unique destinations/ports, protocol and direction ratios, durations and similar statistics"
sampling: "Three aggregation windows (10 minutes, 1 hour, 1 day)"
anomaly_types: "Natural events in production traffic: outages, holidays, structural breaks after infrastructure changes"
labels: "No point-wise anomaly labels"
anomaly_rate: "Not applicable"
license: "See Zenodo records"
released: "TS24: 2024 (Scientific Data 2025); TS26: 2026 (arXiv)"
source: https://zenodo.org/records/13382427
paper: https://www.nature.com/articles/s41597-025-04603-x
code: https://github.com/CESNET/cesnet-tszoo
---

# CESNET-TimeSeries24 and CESNET-TimeSeries26

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--unlabeled">Unlabeled</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Large-scale ISP traffic statistics from the Czech national research network CESNET3, aggregated per IP address, institution and subnet, for forecasting, drift and unsupervised anomaly detection.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Network traffic (ISP) |
| Modality | Multivariate |
| Size | TS24: 40 weeks, ~275 k IP addresses; TS26: ~996 days, 278,466 IPs, 285 institutions, 566 subnets, plus one subnet over ~4.5 years |
| Channels | Per entity: flow, packet and byte counts, unique destinations/ports, protocol and direction ratios, durations and similar statistics |
| Sampling | Three aggregation windows (10 minutes, 1 hour, 1 day) |
| Anomaly types | Natural events in production traffic: outages, holidays, structural breaks after infrastructure changes |
| Labels | No point-wise anomaly labels |
| Anomaly rate | Not applicable |
| License | See Zenodo records |
| Released | TS24: 2024 (Scientific Data 2025); TS26: 2026 (arXiv) |
| Links | [Source](https://zenodo.org/records/13382427) · [Paper](https://www.nature.com/articles/s41597-025-04603-x) · [Code](https://github.com/CESNET/cesnet-tszoo) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The datasets are distributed through Zenodo and the `cesnet-tszoo` package, which downloads from CESNET servers. No preview figure has been generated for this page.

```mermaid
flowchart TB
  N["CESNET3 backbone<br/>flow monitoring"] --> IP["Per-IP series"]
  N --> INS["Per-institution series"]
  N --> SUB["Per-subnet series"]
  IP & INS & SUB --> AGG["Aggregated at<br/>10 min · 1 h · 1 day"]
```

## Origin and collection

CESNET operates the Czech national research and education network. The datasets were derived from flow monitoring at the network edge and released by Koumar, Hynek and colleagues at CESNET and the Czech Technical University. **TimeSeries24** covers 40 weeks; **TimeSeries26** extends the idea to nearly three years so that annual seasonality can be learned, and adds one subnet tracked for about 4.5 years. Both are published at three aggregation granularities and at three entity levels.

## Anomalies and labels

There are no anomaly labels. The papers document notable events such as outages and structural breaks caused by infrastructure changes, which makes the data valuable for unsupervised detection, change-point and concept-drift studies, but scoring a detector requires creating your own labels.

## Format and access

The recommended entry point is the `cesnet-tszoo` Python package, which handles download, entity selection, splits and scaling. Raw files are on Zenodo ([TS24](https://zenodo.org/records/13382427), [TS26](https://zenodo.org/records/21945629)).

## Known issues

- **No ground truth.** There are no anomaly labels; any labelled benchmark built on top of it must document its labelling procedure.
- **Annual seasonality.** The CESNET-TimeSeries26 paper shows that annual seasonality dominates; models trained on less than a year of data cannot learn it, which matters for drift and anomaly studies alike.

## Citation

```bibtex
@article{koumar2025cesnet24,
  title   = {{CESNET-TimeSeries24}: Time Series Dataset for Network Traffic Anomaly Detection and Forecasting},
  author  = {Koumar, Josef and Hynek, Karel and {\v{C}}ejka, Tom{\'a}{\v{s}} and {\v{S}}i{\v{s}}ka, Pavel},
  journal = {Scientific Data},
  volume  = {12},
  pages   = {338},
  year    = {2025},
  doi     = {10.1038/s41597-025-04603-x}
}
```
