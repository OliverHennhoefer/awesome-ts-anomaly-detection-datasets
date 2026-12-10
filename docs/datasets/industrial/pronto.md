---
title: PRONTO Heterogeneous Benchmark Dataset
short: PRONTO
summary: Data from Cranfield University's industrial-scale multiphase flow facility combining process measurements, alarms, high-frequency ultrasonic and pressure signals and operator logs, recorded under normal operation and induced faults.
domain: Process industry (multiphase flow)
modality: Multimodal
provenance: Induced
access: Open
caveat: false
year: 2018
size: "Several hours of runs at varying air and water flow rates, with fault and normal segments"
channels: "Process SCADA variables (flows, pressures, temperatures, valve positions), alarm log, high-frequency ultrasonic flow and pressure, operation log, video"
sampling: "Multi-rate: process data at low rate, ultrasonic flow and pressure sensors at high rate"
anomaly_types: "Air leakage, air blockage, diverted flow, and slugging conditions"
labels: "Fault start and end documented in the operation log"
anomaly_rate: "Fault segments are a substantial part of the recordings"
license: "CC BY 4.0"
released: "2018 (Zenodo); paper 2019"
source: https://zenodo.org/records/1341583
paper: https://doi.org/10.1016/j.jprocont.2019.04.009
---

# PRONTO Heterogeneous Benchmark Dataset

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multimodal</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Data from Cranfield University's industrial-scale multiphase flow facility combining process measurements, alarms, high-frequency ultrasonic and pressure signals and operator logs, recorded under normal operation and induced faults.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Process industry (multiphase flow) |
| Modality | Multimodal |
| Size | Several hours of runs at varying air and water flow rates, with fault and normal segments |
| Channels | Process SCADA variables (flows, pressures, temperatures, valve positions), alarm log, high-frequency ultrasonic flow and pressure, operation log, video |
| Sampling | Multi-rate: process data at low rate, ultrasonic flow and pressure sensors at high rate |
| Anomaly types | Air leakage, air blockage, diverted flow, and slugging conditions |
| Labels | Fault start and end documented in the operation log |
| Anomaly rate | Fault segments are a substantial part of the recordings |
| License | CC BY 4.0 |
| Released | 2018 (Zenodo); paper 2019 |
| Links | [Source](https://zenodo.org/records/1341583) · [Paper](https://doi.org/10.1016/j.jprocont.2019.04.009) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Zenodo. No preview figure has been generated for this page.

```mermaid
flowchart LR
  A["Air supply"] --> M["Mixing point"]
  W["Water supply"] --> M
  M --> R["Riser / pipeline"]
  R --> S["Separator"]
  R -.-> U["Ultrasonic Doppler +<br/>high-frequency pressure"]
  S -.-> P["Process SCADA<br/>+ alarm log"]
```

## Origin and collection

The dataset was produced in the EU Horizon 2020 PRONTO project (Process Network Optimisation) on the Three-Phase Flow Facility at Cranfield University, an industrial-scale test rig used to study oil-gas-water transport. Air and water flows were varied across operating points, and faults were introduced deliberately while every available source was recorded: the process control system, its alarms, dedicated high-frequency sensors and the operators' written log.

## Anomalies and labels

Faults include air leakage, air blockage and diverted flow, introduced at known times; severe slugging also occurs at some operating points. Ground truth is documented through the operation log, so labels for time-series use are derived by the user.

## Format and access

Zenodo archive with process data, alarm data, high-frequency data and the operation log as separate files.

## Known issues

- Multi-rate, multimodal data: aligning process data with high-frequency sensors is part of the task. The technical report in the Zenodo record documents rates and sensors.
- Few fault instances per type; treat aggregate scores with care.

## Citation

```bibtex
@article{stief2019pronto,
  title   = {A heterogeneous benchmark dataset for data analytics: Multiphase flow facility case study},
  author  = {Stief, Anna and Tan, Ruomu and Cao, Yi and Ottewill, James R. and Thornhill, Nina F. and Baranowski, Jerzy},
  journal = {Journal of Process Control},
  volume  = {79},
  pages   = {41--55},
  year    = {2019},
  doi     = {10.1016/j.jprocont.2019.04.009}
}
```
