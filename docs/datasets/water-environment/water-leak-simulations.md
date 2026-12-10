---
title: Leak Simulations in Experimental Water Distribution Systems
short: Water Leak Simulations
summary: 280 thirty-second recordings from accelerometers, hydrophones and dynamic pressure sensors on a PVC laboratory water network at Texas A&M, covering four leak types and no-leak controls in looped and branched layouts.
domain: Water distribution (leak detection)
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2023
size: "280 recordings of 30 s (140 per topology)"
channels: "Accelerometers and dynamic pressure sensors (51.2 kHz), hydrophones (8 kHz), at two sensor sets"
sampling: "51.2 kHz and 8 kHz"
anomaly_types: "Orifice leak, longitudinal crack, circumferential crack, gasket leak"
labels: "Per recording: leak type (or no leak), topology, background demand and noise condition"
anomaly_rate: "Per recording"
license: "CC BY 4.0 (Mendeley Data)"
released: "2023 (Mendeley Data; Data in Brief)"
source: https://data.mendeley.com/datasets/tbrnp6vrnj/1
paper: https://doi.org/10.1016/j.dib.2023.109148
---

# Leak Simulations in Experimental Water Distribution Systems

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">280 thirty-second recordings from accelerometers, hydrophones and dynamic pressure sensors on a PVC laboratory water network at Texas A&M, covering four leak types and no-leak controls in looped and branched layouts.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Water distribution (leak detection) |
| Modality | Multivariate |
| Size | 280 recordings of 30 s (140 per topology) |
| Channels | Accelerometers and dynamic pressure sensors (51.2 kHz), hydrophones (8 kHz), at two sensor sets |
| Sampling | 51.2 kHz and 8 kHz |
| Anomaly types | Orifice leak, longitudinal crack, circumferential crack, gasket leak |
| Labels | Per recording: leak type (or no leak), topology, background demand and noise condition |
| Anomaly rate | Per recording |
| License | CC BY 4.0 (Mendeley Data) |
| Released | 2023 (Mendeley Data; Data in Brief) |
| Links | [Source](https://data.mendeley.com/datasets/tbrnp6vrnj/1) · [Paper](https://doi.org/10.1016/j.dib.2023.109148) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The recordings are on Mendeley Data, which was not reachable when the figures for this site were generated.

```mermaid
flowchart TB
  T["PVC testbed · 47 m · 152 mm pipe"] --> L["Looped layout"]
  T --> B["Branched layout"]
  L & B --> C["Leak type × background condition<br/>(demand 0 / 0.18 / 0.47 L/s, transient, noise)"]
  C --> S["Accelerometer · hydrophone · dynamic pressure<br/>30 s each"]
```

## Origin and collection

Mohsen Aghashahi, Lina Sela and M. Katherine Banks built a laboratory water distribution testbed at Texas A&M University: 47 m of 152.4 mm schedule-80 PVC pipe on a 7.5 m × 5 m footprint, configurable as a looped or a branched network. Leaks were created with interchangeable fittings, and each condition was recorded for 30 seconds by three sensor types at two sensor positions.

## Anomalies and labels

Four leak types (orifice, longitudinal crack, circumferential crack, gasket leak) and no-leak controls were combined with six background conditions: three steady demands, a demand transient at about 20 s (0.47 to 0 L/s), and added traffic or electric-saw noise. Labels are per recording.

## Format and access

Folders per sensor type with one file per recording; background-noise recordings are included in the hydrophone folder.

## Known issues

- Laboratory conditions with short recordings; field leaks in buried metal or concrete pipes behave differently.
- The task is closer to classification of recordings than to locating an anomaly within a long series.

## Citation

```bibtex
@article{aghashahi2023leak,
  title   = {Benchmarking dataset for leak detection and localization in water distribution systems},
  author  = {Aghashahi, Mohsen and Sela, Lina and Banks, M. Katherine},
  journal = {Data in Brief},
  volume  = {48},
  pages   = {109148},
  year    = {2023},
  doi     = {10.1016/j.dib.2023.109148}
}
```
