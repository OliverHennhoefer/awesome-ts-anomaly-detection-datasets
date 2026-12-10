---
title: Batch Distillation Anomaly Detection Dataset
short: Batch Distillation
summary: 119 physical experiments on a laboratory batch distillation plant, many paired as fault-free and anomalous runs, with 1 Hz sensor and actuator data, NMR concentration profiles, video, audio and ontology-based expert annotations.
domain: Chemical process (laboratory scale)
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2025
size: "119 experiments (about 40 fault-free, 79 anomalous); 95 GB including video and audio"
channels: "18 sensors and 13 actuators at 1 Hz, plus benchtop NMR, offline GC samples, webcam images and audio"
sampling: "1 second (process data); images every 2 seconds"
anomaly_types: "Actuator set-point changes (heating, cooling, pressure, reflux), sensor noise or drift, foaming agents, nitrogen addition, valve-induced fluid-dynamics changes, and some unintended faults such as cooling-water loss"
labels: "Expert annotations following an FMEA-style ontology (perturbation, mode, local effect; transient, recurrent or permanent), stored as YAML"
anomaly_rate: "Run-level pairing; per-point rate depends on the annotation mapping"
license: "CC BY 4.0"
released: "2025 (arXiv); Scientific Data 2026"
source: https://zenodo.org/records/17395543
paper: https://doi.org/10.1038/s41597-026-07124-3
---

# Batch Distillation Anomaly Detection Dataset

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">119 physical experiments on a laboratory batch distillation plant, many paired as fault-free and anomalous runs, with 1 Hz sensor and actuator data, NMR concentration profiles, video, audio and ontology-based expert annotations.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Chemical process (laboratory scale) |
| Modality | Multivariate |
| Size | 119 experiments (about 40 fault-free, 79 anomalous); 95 GB including video and audio |
| Channels | 18 sensors and 13 actuators at 1 Hz, plus benchtop NMR, offline GC samples, webcam images and audio |
| Sampling | 1 second (process data); images every 2 seconds |
| Anomaly types | Actuator set-point changes (heating, cooling, pressure, reflux), sensor noise or drift, foaming agents, nitrogen addition, valve-induced fluid-dynamics changes, and some unintended faults such as cooling-water loss |
| Labels | Expert annotations following an FMEA-style ontology (perturbation, mode, local effect; transient, recurrent or permanent), stored as YAML |
| Anomaly rate | Run-level pairing; per-point rate depends on the annotation mapping |
| License | CC BY 4.0 |
| Released | 2025 (arXiv); Scientific Data 2026 |
| Links | [Source](https://zenodo.org/records/17395543) · [Paper](https://doi.org/10.1038/s41597-026-07124-3) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Zenodo (about 95 GB in ZIP archives). No preview figure has been generated for this page.

```mermaid
flowchart LR
  subgraph Plant["Laboratory batch distillation"]
    R["Reboiler (2 L)<br/>jacket + immersion heater"] --> C["Packed glass column<br/>~12 theoretical stages"] --> K["Condenser +<br/>reflux divider"]
  end
  Plant --> S["18 sensors · 13 actuators<br/>1 Hz CSV"]
  Plant --> N["Online NMR<br/>+ offline GC"]
  Plant --> V["3 webcams · audio"]
  S & N & V --> A["Ontology-based<br/>expert annotations (YAML)"]
```

## Origin and collection

The dataset comes from the Laboratory of Engineering Thermodynamics at RPTU Kaiserslautern-Landau and partners (Fraunhofer ITWM, TU Munich). A modified glass batch distillation plant with a 2 L stirred reboiler and a 30 mm packed column was operated under subambient pressure on three mixtures: 1-butanol/2-propanol/water, acetone/1-butanol/methanol, and ethanol/2-propanol. Most anomalous runs have a fault-free twin run at the same operating point, which makes direct comparison possible.

## Anomalies and labels

Anomalies were induced deliberately: actuator set-points changed (main heat supply, heat compensation, condenser cooling, pressure control, reflux ratio), control-loop sensors corrupted with noise or drift, substances such as foaming agents or nitrogen added, and fluid dynamics altered with valves. A few genuine faults that happened during experiments, such as a cooling-water failure that let the column run dry, are included and documented.

Annotations follow an ontology aligned with SSN/SOSA and an FMEA-like structure: each perturbation has a mode and a documented local effect, and is classified as transient, recurrent or permanent. Labels cover the operation phase of each run.

## Format and access

ZIP archives per experiment on Zenodo with CSV time series, YAML metadata and annotations, NMR spectra-derived concentrations, MP4 video and WAV audio. A CSV matrix shows which modalities exist for which experiment.

## Known issues

- One plant and three mixtures: generalisation to other units is untested.
- The process is inherently non-stationary (batch operation), so "normal" changes over each run; detectors that assume stationarity perform poorly, as the authors' preliminary tests show.
- Some documented perturbations have no visible effect in the sensor data.

## Citation

```bibtex
@article{arweiler2026batchdistillation,
  title   = {Batch Distillation Data for Developing Machine Learning Anomaly Detection Methods},
  author  = {Arweiler, Justus and Jungjohann, Indra and Muraleedharan, Aparna and Leitte, Heike and Burger, Jakob and M{\"u}nnemann, Kerstin and Jirasek, Fabian and Hasse, Hans},
  journal = {Scientific Data},
  volume  = {13},
  pages   = {513},
  year    = {2026},
  doi     = {10.1038/s41597-026-07124-3}
}
```
