---
title: Controlled Anomalies Time Series (CATS)
short: CATS
summary: Five million seconds of noise-free data from a simulated dynamical system with operator commands, external stimuli and telemetry, containing 200 injected anomalies with root-cause channel metadata.
domain: Simulated system (space-operations style)
modality: Multivariate
provenance: Synthetic
access: Open
caveat: false
year: 2023
size: "About 5 M time steps; first 1 M nominal, remaining 4 M with 200 anomalous segments"
channels: "17: 4 control commands, 3 environmental stimuli, 10 telemetry readings"
sampling: "1 Hz"
anomaly_types: "Several categories of injected anomalies with propagation through coupled dynamics"
labels: "Per-step label plus metadata.csv with root-cause channel, affected channels and category per anomaly"
anomaly_rate: "200 segments in 4 M steps"
license: "CC BY 4.0"
released: "2023 (Zenodo; v2 removed overlapping anomalies)"
source: https://zenodo.org/records/8338435
---

# Controlled Anomalies Time Series (CATS)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--synthetic">Synthetic anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Five million seconds of noise-free data from a simulated dynamical system with operator commands, external stimuli and telemetry, containing 200 injected anomalies with root-cause channel metadata.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Simulated system (space-operations style) |
| Modality | Multivariate |
| Size | About 5 M time steps; first 1 M nominal, remaining 4 M with 200 anomalous segments |
| Channels | 17: 4 control commands, 3 environmental stimuli, 10 telemetry readings |
| Sampling | 1 Hz |
| Anomaly types | Several categories of injected anomalies with propagation through coupled dynamics |
| Labels | Per-step label plus metadata.csv with root-cause channel, affected channels and category per anomaly |
| Anomaly rate | 200 segments in 4 M steps |
| License | CC BY 4.0 |
| Released | 2023 (Zenodo; v2 removed overlapping anomalies) |
| Links | [Source](https://zenodo.org/records/8338435) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Zenodo (2 GB). No preview figure has been generated for this page.

```mermaid
flowchart LR
  C["4 commands<br/>(operator / controller)"] --> SYS["Simulated<br/>dynamical system"]
  E["3 external stimuli"] --> SYS
  SYS --> T["10 telemetry channels"]
  A["Injected anomaly<br/>(root-cause channel)"] -.-> SYS
  SYS -.-> P["Propagation to<br/>affected channels"]
```

## Origin and collection

CATS was created by Patrick Fleith at Solenix Engineering, a company that builds operations software for space missions. The aim was a benchmark where everything is known: inputs (commands and stimuli) are recorded alongside outputs (telemetry), signals are noise-free, there are no missing values, and every anomaly comes with the channel where it originates and the channels it reaches. This makes CATS useful for root-cause analysis and for checking whether detectors exploit inputs-to-outputs relations.

## Anomalies and labels

The first million seconds are purely nominal and serve as training data. In the remaining four million, 200 anomalous segments were injected. Version 1 contained overlapping anomalies (190 distinct segments); version 2 removed the overlaps. `metadata.csv` records the category, root-cause channel and affected channels of each anomaly.

## Format and access

`data.csv` (1.5 GB) or `data.parquet` (555 MB), `metadata.csv`, and a design document (PDF). TSB-AD includes CATS as "CATSv2".

## Known issues

- Noise-free simulation: real-world difficulty from noise, drift and missing data is absent by design.
- Use version 2 and state it; results on version 1 are not directly comparable.

## Citation

```bibtex
@misc{fleith2023cats,
  title     = {Controlled Anomalies Time Series ({CATS}) Dataset},
  author    = {Fleith, Patrick},
  publisher = {Zenodo},
  year      = {2023},
  doi       = {10.5281/zenodo.8338435}
}
```
