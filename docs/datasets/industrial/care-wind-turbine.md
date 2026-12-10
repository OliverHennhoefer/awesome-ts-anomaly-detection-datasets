---
title: Wind Turbine SCADA for Early Fault Detection (CARE)
short: CARE Wind Turbine SCADA
summary: Real 10-minute SCADA data from 36 turbines in three wind farms, organised into 95 evaluation datasets with 44 labelled periods leading up to faults and 51 normal periods, released with the CARE score.
domain: Wind energy
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2024
size: "95 datasets (44 anomaly, 51 normal) from 36 turbines; 89 turbine-years of operation"
channels: "Farm-specific SCADA signals plus status codes: 86 (farm A), 257 (farm B) and 957 (farm C) features"
sampling: "10 minutes"
anomaly_types: "Developing component faults (gearbox, generator, bearings, transformer, hydraulics …) before the documented failure"
labels: "Event windows before confirmed faults; status IDs mark normal and abnormal operation"
anomaly_rate: "Event-based"
license: "CC BY-SA 4.0"
released: "2024 (Zenodo, several versions; MDPI Data)"
source: https://zenodo.org/records/10958775
paper: https://arxiv.org/abs/2404.10320
---

# Wind Turbine SCADA for Early Fault Detection (CARE)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Real 10-minute SCADA data from 36 turbines in three wind farms, organised into 95 evaluation datasets with 44 labelled periods leading up to faults and 51 normal periods, released with the CARE score.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Wind energy |
| Modality | Multivariate |
| Size | 95 datasets (44 anomaly, 51 normal) from 36 turbines; 89 turbine-years of operation |
| Channels | Farm-specific SCADA signals plus status codes: 86 (farm A), 257 (farm B) and 957 (farm C) features |
| Sampling | 10 minutes |
| Anomaly types | Developing component faults (gearbox, generator, bearings, transformer, hydraulics …) before the documented failure |
| Labels | Event windows before confirmed faults; status IDs mark normal and abnormal operation |
| Anomaly rate | Event-based |
| License | CC BY-SA 4.0 |
| Released | 2024 (Zenodo, several versions; MDPI Data) |
| Links | [Source](https://zenodo.org/records/10958775) · [Paper](https://arxiv.org/abs/2404.10320) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Zenodo. No preview figure has been generated for this page.

```mermaid
flowchart LR
  T["Training period<br/>(normal behaviour)"] --> P["Prediction period"]
  P --> E{"Event dataset?"}
  E -->|yes| F["Detect before<br/>fault occurs"]
  E -->|no| N["Raise no alarm"]
  F & N --> C["CARE score:<br/>Coverage · Accuracy ·<br/>Reliability · Earliness"]
```

## Origin and collection

The dataset was released by Fraunhofer IEE (Gück, Roelofs and Faulstich) to give the wind industry a common, realistic benchmark for early fault detection. It contains SCADA data from three wind farms totalling 36 turbines: farm A is an onshore farm in Portugal whose data come from the EDP open data platform, farms B and C are offshore farms in Germany. Each of the 95 datasets is one turbine over a training period and a prediction period; 44 prediction periods lead up to a documented fault, 51 contain normal operation only.

## Anomalies and labels

For event datasets, the anomalous period before the failure is labelled, and the fault description (component, type) is provided. A status column distinguishes normal operation from curtailment, maintenance and other abnormal states, which should be excluded or handled explicitly.

## Format and access

One CSV per dataset per farm, with a description file listing the event, training and prediction periods, and a feature description file per farm. The CARE scoring code is available from the authors.

## Known issues

- Feature sets differ between farms, and features are anonymised to different degrees.
- The Zenodo record has several versions in which some labels were corrected (version 1 lists 45 anomaly and 50 normal datasets; the paper reports 44 and 51). Use the latest version and state it.
- The CARE score rewards early detection and penalises false alarms on normal datasets; results under CARE are not comparable with point-wise F1.

## Citation

```bibtex
@article{guck2024care,
  title   = {{CARE} to Compare: A Real-World Benchmark Dataset for Early Fault Detection in Wind Turbine Data},
  author  = {G{\"u}ck, Christian and Roelofs, Cyriana M. A. and Faulstich, Stefan},
  journal = {Data},
  volume  = {9},
  number  = {12},
  pages   = {138},
  year    = {2024},
  doi     = {10.3390/data9120138}
}
```
