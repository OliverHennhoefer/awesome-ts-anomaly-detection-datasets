---
title: Hourly Anomaly Scores and Leak Labels for Urban Water Distribution
short: Urban Water Leak Scores
summary: One year of hourly, multi-source data from a Slovak water utility, converted into standardised anomaly scores and linked to confirmed leak records from the utility's operational system.
domain: Urban water distribution
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2025
size: "One year of hourly rows (820 kB)"
channels: "18 anomaly-score features derived from SCADA (flow, pressure), energy (kW, kvar) and environmental data (groundwater, temperature, humidity)"
sampling: "1 hour"
anomaly_types: "Confirmed real leaks in the distribution network"
labels: "fault_d7: 1 if the hour lies within ±7 days of a confirmed leak"
anomaly_rate: "Inflated by the ±7-day window around each leak"
license: "CC BY 4.0"
released: "2025 (Zenodo); Scientific Data 2026"
source: https://zenodo.org/records/15096167
paper: https://www.nature.com/articles/s41597-026-07203-5
---

# Hourly Anomaly Scores and Leak Labels for Urban Water Distribution

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">One year of hourly, multi-source data from a Slovak water utility, converted into standardised anomaly scores and linked to confirmed leak records from the utility's operational system.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Urban water distribution |
| Modality | Multivariate |
| Size | One year of hourly rows (820 kB) |
| Channels | 18 anomaly-score features derived from SCADA (flow, pressure), energy (kW, kvar) and environmental data (groundwater, temperature, humidity) |
| Sampling | 1 hour |
| Anomaly types | Confirmed real leaks in the distribution network |
| Labels | fault_d7: 1 if the hour lies within ±7 days of a confirmed leak |
| Anomaly rate | Inflated by the ±7-day window around each leak |
| License | CC BY 4.0 |
| Released | 2025 (Zenodo); Scientific Data 2026 |
| Links | [Source](https://zenodo.org/records/15096167) · [Paper](https://www.nature.com/articles/s41597-026-07203-5) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Zenodo. No preview figure has been generated for this page.

```mermaid
flowchart LR
  S["SCADA<br/>flow, pressure"] --> A["Elastic ML +<br/>Isolation Forest"]
  E["Energy<br/>kW, kvar"] --> A
  V["Environment<br/>groundwater, temperature, humidity"] --> A
  A --> SC["Anomaly scores 0–100<br/>(18 retained features)"]
  L["Confirmed leak records"] --> Y["±7-day label window"]
  SC & Y --> D["Hourly table"]
```

## Origin and collection

The dataset was published by Ján Bábela, Michal Munk and Daša Munková (Constantine the Philosopher University in Nitra and University of Pardubice) using one year of data from an anonymised Slovak water utility. Rather than raw sensor values, it provides **anomaly scores**: each source was passed through Elastic Machine Learning and Isolation Forest, and the scores were standardised to 0 to 100. Eighteen features were retained by their association with the leak labels (Goodman-Kruskal gamma).

## Anomalies and labels

Leaks are real and confirmed in the utility's operational information system. The label `fault_d7` marks every hour within seven days before or after a leak, reflecting uncertainty about when a leak starts to influence measurements.

## Format and access

One CSV (`input_model_potenc_predXfault7_A.csv`) and a README on Zenodo.

## Known issues

- Features are model outputs, not raw measurements, so the dataset benchmarks *fault prediction from anomaly scores* rather than raw-signal anomaly detection.
- Feature selection used the labels, which biases any evaluation on the same labels.
- The ±7-day window makes many hours positive per leak; event-level evaluation is more meaningful than point-wise scores.

## Citation

```bibtex
@article{babela2026urbanwater,
  title   = {A multisource dataset for anomaly detection and fault prediction in urban water distribution networks},
  author  = {B{\'a}bela, J{\'a}n and Munk, Michal and Munkov{\'a}, Da{\v{s}}a},
  journal = {Scientific Data},
  volume  = {13},
  pages   = {901},
  year    = {2026},
  doi     = {10.1038/s41597-026-07203-5}
}
```
