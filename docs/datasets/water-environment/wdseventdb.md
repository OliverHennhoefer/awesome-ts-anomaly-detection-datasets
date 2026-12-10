---
title: WDSEventDB
short: WDSEventDB
summary: Real-time data from a sensor-instrumented, hardware-in-the-loop water distribution testbed at Lehigh University containing cyberattack, leakage and sensor-failure events for event diagnosis.
domain: Water distribution (security and faults)
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2025
size: "One archive (2.3 MB compressed)"
channels: "Testbed sensors (pressure, flow, level and related signals)"
sampling: "Real-time testbed logging (see record)"
anomaly_types: "Cyberattacks, leakages and sensor failures"
labels: "Event type and timing per scenario"
anomaly_rate: "Scenario-based"
license: "CC BY 4.0"
released: "2025 (Zenodo)"
source: https://zenodo.org/records/17547955
---

# WDSEventDB

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Real-time data from a sensor-instrumented, hardware-in-the-loop water distribution testbed at Lehigh University containing cyberattack, leakage and sensor-failure events for event diagnosis.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Water distribution (security and faults) |
| Modality | Multivariate |
| Size | One archive (2.3 MB compressed) |
| Channels | Testbed sensors (pressure, flow, level and related signals) |
| Sampling | Real-time testbed logging (see record) |
| Anomaly types | Cyberattacks, leakages and sensor failures |
| Labels | Event type and timing per scenario |
| Anomaly rate | Scenario-based |
| License | CC BY 4.0 |
| Released | 2025 (Zenodo) |
| Links | [Source](https://zenodo.org/records/17547955) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Zenodo. No preview figure has been generated, and details such as sensor list and sampling rate could not be verified from the record's description; consult the archive.

```mermaid
flowchart LR
  H["Physical WDS testbed<br/>(pumps, tanks, pipes, sensors)"] <--> S["Hardware-in-the-loop<br/>control / dispatch"]
  H --> E1["Cyberattack scenarios"]
  H --> E2["Leakage scenarios"]
  H --> E3["Sensor-failure scenarios"]
```

## Origin and collection

WDSEventDB was released by Nazia Raza, Oluwabunmi Iwakin, Daniela Vilacres, Saskia Anindya Putri and Faegheh Moazeni at Lehigh University. It comes from a water distribution testbed operated in real time with hardware-in-the-loop control, used in the group's work on multimodal event detection and data-driven economic dispatch (EWRI Congress 2025).

## Anomalies and labels

Three event families are covered: cyberattacks on the control system, physical leakages and sensor failures. Distinguishing among them, not just detecting that something happened, is the intended task ("event diagnosis").

## Format and access

One ZIP archive on Zenodo.

## Known issues

- Very new dataset with limited documentation in the record; read the archive's own notes before use.
- Testbed scale and scripted events limit transfer to real networks.

## Citation

```bibtex
@misc{raza2025wdseventdb,
  title     = {{WDSEventDB}: A real-time benchmark dataset for event diagnosis in water distribution networks},
  author    = {Raza, Nazia and Iwakin, Oluwabunmi and Vilacres, Daniela and Putri, Saskia Anindya and Moazeni, Faegheh},
  publisher = {Zenodo},
  year      = {2025},
  doi       = {10.5281/zenodo.17547955}
}
```
