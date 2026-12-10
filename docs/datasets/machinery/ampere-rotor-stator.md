---
title: Rotor and Stator Faults in Rotating Machines (AMPERE)
short: Rotor & Stator Faults (AMPERE)
summary: Speed, current, voltage and vibration measurements from a three-phase squirrel-cage asynchronous motor test bench with an ageing bearing, broken rotor bars and an unbalanced power supply, recorded at several load levels.
domain: Rotating machinery (electric motors)
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2023
size: "50 experiments (25 rotor/bearing, 25 stator), one 5-second acquisition each"
channels: "11 columns: time, three phase voltages, three phase currents, speed, three accelerometers"
sampling: "20 kHz"
anomaly_types: "Ageing bearing, broken rotor bars, unbalanced supply (stator-side) faults"
labels: "Per-experiment fault condition"
anomaly_rate: "Per experiment"
license: "CC BY 3.0"
released: "2023 (UBFC data repository)"
source: https://search-data.ubfc.fr/FR-13002091000019-2023-03-06-03_AMPERE-Detection-and-diagnostics-of-rotor-and.html
---

# Rotor and Stator Faults in Rotating Machines (AMPERE)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Speed, current, voltage and vibration measurements from a three-phase squirrel-cage asynchronous motor test bench with an ageing bearing, broken rotor bars and an unbalanced power supply, recorded at several load levels.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Rotating machinery (electric motors) |
| Modality | Multivariate |
| Size | 50 experiments (25 rotor/bearing, 25 stator), one 5-second acquisition each |
| Channels | 11 columns: time, three phase voltages, three phase currents, speed, three accelerometers |
| Sampling | 20 kHz |
| Anomaly types | Ageing bearing, broken rotor bars, unbalanced supply (stator-side) faults |
| Labels | Per-experiment fault condition |
| Anomaly rate | Per experiment |
| License | CC BY 3.0 |
| Released | 2023 (UBFC data repository) |
| Links | [Source](https://search-data.ubfc.fr/FR-13002091000019-2023-03-06-03_AMPERE-Detection-and-diagnostics-of-rotor-and.html) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The record is hosted on the Université Bourgogne Franche-Comté data portal, which blocks automated access. No preview figure has been generated; consult the record for file details.

```mermaid
flowchart LR
  S["Supply<br/>(balanced / unbalanced)"] --> M["Squirrel-cage<br/>asynchronous motor"] --> L["Load<br/>(several levels)"]
  M -.-> E["Currents, voltages"]
  M -.-> V["Vibration, speed"]
```

## Origin and collection

Published in 2023 on the UBFC research data portal under the AMPERE label, alongside the [LASPI gearbox](laspi-gearbox.md) dataset. A three-phase asynchronous motor with a squirrel-cage rotor was run in healthy condition and with deliberately introduced faults while speed, electrical quantities and vibration were recorded.

## Anomalies and labels

The record describes an ageing bearing, broken rotor bars and an unbalanced power supply, each recorded at several load levels. Labels are per experiment.

## Format and access

Download from the UBFC record (DOI 10.25666/DATAUBFC-2023-03-06-03).

## Known issues

- Few distinct physical conditions; evaluate with splits by experiment, not by window.

## Citation

```bibtex
@misc{ampere2023rotorstator,
  title     = {{AMPERE}: Detection and diagnostics of rotor and stator faults in rotating machines},
  author    = {Soualhi, Moncef and Soualhi, Abdenour and Nguyen, Thi-Phuong Khanh and Medjaher, Kamal and Clerc, Guy and Razik, Hubert},
  publisher = {Laboratoire Amp{\`e}re},
  year      = {2023},
  doi       = {10.25666/DATAUBFC-2023-03-06-03}
}
```
