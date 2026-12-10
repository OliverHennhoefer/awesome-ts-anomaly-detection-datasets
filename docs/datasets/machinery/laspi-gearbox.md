---
title: Gearbox Faults (LASPI)
short: Gearbox Faults (LASPI)
summary: Current, voltage and vibration measurements from an electromechanical drive (three-phase asynchronous motor driving a gearbox) in seven experiments with different health states of bearings and gears, under varying operating conditions.
domain: Rotating machinery (gearbox)
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2023
size: "Seven experiments, each covering several operating conditions"
channels: "Motor currents and voltages; vibration"
sampling: "See data record"
anomaly_types: "Induced gearbox faults (bearings and gears) at different health states"
labels: "Per-experiment health state"
anomaly_rate: "Per experiment"
license: "See data record"
released: "2023 (UBFC data repository)"
source: https://search-data.ubfc.fr/FR-13002091000019-2023-03-06_LASPI-Detection-and-diagnostics-of-gearbox.html
---

# Gearbox Faults (LASPI)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Current, voltage and vibration measurements from an electromechanical drive (three-phase asynchronous motor driving a gearbox) in seven experiments with different health states of bearings and gears, under varying operating conditions.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Rotating machinery (gearbox) |
| Modality | Multivariate |
| Size | Seven experiments, each covering several operating conditions |
| Channels | Motor currents and voltages; vibration |
| Sampling | See data record |
| Anomaly types | Induced gearbox faults (bearings and gears) at different health states |
| Labels | Per-experiment health state |
| Anomaly rate | Per experiment |
| License | See data record |
| Released | 2023 (UBFC data repository) |
| Links | [Source](https://search-data.ubfc.fr/FR-13002091000019-2023-03-06_LASPI-Detection-and-diagnostics-of-gearbox.html) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The record is hosted on the Université Bourgogne Franche-Comté data portal, which blocks automated access. No preview figure has been generated, and some technical details (sampling rates, file layout) could not be verified for this page; consult the record.

```mermaid
flowchart LR
  S["Power supply"] --> M["Three-phase<br/>asynchronous motor"] --> G["Gearbox<br/>(bearings + gears)"] --> L["Load"]
  M -.-> I["Current + voltage<br/>sensors"]
  G -.-> V["Vibration<br/>sensors"]
```

## Origin and collection

The dataset was published in 2023 on the UBFC research data portal under the LASPI label (Laboratoire d'Analyse des Signaux et des Processus Industriels). An electromechanical driving system, a three-phase asynchronous motor driving a gearbox, was instrumented with electrical and vibration sensors. Seven experiments cover different health states of the gearbox components, each tested under several operating conditions.

## Anomalies and labels

Faults are introduced into gearbox bearings and gears. Labels are given per experiment (health state), so anomaly detection uses the healthy experiment as reference.

## Format and access

Download from the UBFC record. The record has a DOI (10.25666/DATAUBFC-2023-03-06) and has been cited in fault-diagnosis studies.

## Known issues

- Seven experiments is a small number of distinct conditions; window-level random splits leak between train and test (as for [CWRU](cwru-bearing.md)).

## Citation

```bibtex
@misc{laspi2023gearbox,
  title     = {{LASPI}: Detection and diagnostics of gearbox faults},
  publisher = {Universit{\'e} Bourgogne Franche-Comt{\'e}},
  year      = {2023},
  doi       = {10.25666/DATAUBFC-2023-03-06}
}
```
