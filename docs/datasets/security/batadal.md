---
title: BATADAL
short: BATADAL
summary: Hourly SCADA readings from the simulated C-Town water distribution network, released for the Battle of the Attack Detection Algorithms with one year of normal operation and two periods containing cyber-physical attacks.
domain: Water distribution (ICS security)
modality: Multivariate
provenance: Simulated
access: Open
caveat: false
year: 2017
size: "Training 1: one year of normal data; training 2: about six months with attacks; test: about three months with attacks"
channels: "43 SCADA variables: 7 tank levels, pump and valve flows and statuses, junction pressures"
sampling: "1 hour"
anomaly_types: "Simulated cyber-physical attacks (sensor and actuator manipulation, concealment by replaying data)"
labels: "ATT_FLAG per hour; training set 2 is only partially labelled by design, test labels released after the competition"
anomaly_rate: "Seven attacks in training set 2 and seven in the test set"
license: "Public challenge data (see website)"
released: "2017 (challenge); results paper 2018"
source: https://www.batadal.net/index.html
paper: https://doi.org/10.1061/(ASCE)WR.1943-5452.0000969
---

# BATADAL

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--simulated">Simulated anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Hourly SCADA readings from the simulated C-Town water distribution network, released for the Battle of the Attack Detection Algorithms with one year of normal operation and two periods containing cyber-physical attacks.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Water distribution (ICS security) |
| Modality | Multivariate |
| Size | Training 1: one year of normal data; training 2: about six months with attacks; test: about three months with attacks |
| Channels | 43 SCADA variables: 7 tank levels, pump and valve flows and statuses, junction pressures |
| Sampling | 1 hour |
| Anomaly types | Simulated cyber-physical attacks (sensor and actuator manipulation, concealment by replaying data) |
| Labels | ATT_FLAG per hour; training set 2 is only partially labelled by design, test labels released after the competition |
| Anomaly rate | Seven attacks in training set 2 and seven in the test set |
| License | Public challenge data (see website) |
| Released | 2017 (challenge); results paper 2018 |
| Links | [Source](https://www.batadal.net/index.html) · [Paper](https://doi.org/10.1061/(ASCE)WR.1943-5452.0000969) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The CSV files are served from the challenge website, which was not reachable when the figures for this site were generated.

```mermaid
flowchart LR
  T1["Training set 1<br/>~1 year · normal only"] --> M["Model of normal<br/>C-Town operation"]
  T2["Training set 2<br/>~6 months · 7 attacks<br/>(partially labelled)"] --> M
  M --> D{"Detector"}
  TE["Test set<br/>~3 months · 7 attacks"] --> D
  D --> S["Score: time-to-detection<br/>+ classification accuracy"]
```

## Origin and collection

The Battle of the Attack Detection Algorithms (BATADAL) was a 2017 competition organised by water-network and security researchers (SUTD, Technion, KIOS and others). Data was generated with **epanetCPA**, a toolbox that couples the EPANET hydraulic simulator with models of cyber attacks on the SCADA system, applied to **C-Town**, a medium-sized benchmark network with seven tanks, several pumping stations and remotely controlled pumps and valves.

## Anomalies and labels

Attacks include altering tank-level readings, changing pump schedules or valve settings through compromised PLCs, and concealing the effect by replaying or manipulating SCADA data. Training set 2 deliberately labels only some attack hours (`ATT_FLAG`, with `-999` for unknown) to mimic a realistic situation; the test labels were published with the results paper.

## Format and access

Three CSV files (`BATADAL_dataset03.csv`, `BATADAL_dataset04.csv`, `BATADAL_test_dataset.csv`) with a `DATETIME` column, the 43 variables and the flag. Small enough to use in teaching.

## Known issues

- Hourly resolution and a fully simulated plant mean no sensor noise patterns of real hardware.
- Only 14 attacks in total; per-attack results are more informative than aggregate F1.

## Citation

```bibtex
@article{taormina2018batadal,
  title   = {Battle of the Attack Detection Algorithms: Disclosing Cyber Attacks on Water Distribution Networks},
  author  = {Taormina, Riccardo and Galelli, Stefano and Tippenhauer, Nils Ole and Salomons, Elad and Ostfeld, Avi and Eliades, Demetrios G. and others},
  journal = {Journal of Water Resources Planning and Management},
  volume  = {144},
  number  = {8},
  pages   = {04018048},
  year    = {2018},
  doi     = {10.1061/(ASCE)WR.1943-5452.0000969}
}
```
