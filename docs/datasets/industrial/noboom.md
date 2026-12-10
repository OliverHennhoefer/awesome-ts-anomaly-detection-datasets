---
title: "NoBOOM: Chemical Process Datasets"
short: NoBOOM
summary: A collection of anomaly-detection datasets from real chemical processes, combining labelled data from an industrial BASF process with laboratory- and pilot-scale plants that come with full operational documentation.
domain: Chemical process industry
modality: Multivariate
provenance: Mixed
access: Open
caveat: false
year: 2025
size: "Several datasets at industrial, pilot and laboratory scale (see paper)"
channels: "Process sensors per plant (temperatures, pressures, flows, levels, actuator signals)"
sampling: "Plant-specific"
anomaly_types: "Real process anomalies at the industrial plant; induced faults at pilot and lab scale"
labels: "Expert labels; lab and pilot plants with documented configuration, operation and anomaly events"
anomaly_rate: "Dataset-specific"
license: "Data: see Kaggle page; code: MIT"
released: "2025 (NeurIPS Datasets and Benchmarks)"
source: https://www.kaggle.com/datasets/faebs94/noboom-anomaly-detection-in-chemical-processes
paper: https://openreview.net/forum?id=qiLboR0ocm
code: https://github.com/wagner-d/noboom
---

# NoBOOM: Chemical Process Datasets

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">A collection of anomaly-detection datasets from real chemical processes, combining labelled data from an industrial BASF process with laboratory- and pilot-scale plants that come with full operational documentation.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Chemical process industry |
| Modality | Multivariate |
| Size | Several datasets at industrial, pilot and laboratory scale (see paper) |
| Channels | Process sensors per plant (temperatures, pressures, flows, levels, actuator signals) |
| Sampling | Plant-specific |
| Anomaly types | Real process anomalies at the industrial plant; induced faults at pilot and lab scale |
| Labels | Expert labels; lab and pilot plants with documented configuration, operation and anomaly events |
| Anomaly rate | Dataset-specific |
| License | Data: see Kaggle page; code: MIT |
| Released | 2025 (NeurIPS Datasets and Benchmarks) |
| Links | [Source](https://www.kaggle.com/datasets/faebs94/noboom-anomaly-detection-in-chemical-processes) · [Paper](https://openreview.net/forum?id=qiLboR0ocm) · [Code](https://github.com/wagner-d/noboom) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    Version 1.0.0 of the data is hosted on Kaggle, which requires an account. No preview figure has been generated.

```mermaid
flowchart TB
  N["NoBOOM"] --> I["Industrial scale<br/>running BASF process<br/>(partially anonymised)"]
  N --> P["Pilot scale<br/>plant configuration + operation logs"]
  N --> L["Laboratory scale<br/>e.g. batch distillation"]
```

## Origin and collection

NoBOOM was assembled by a consortium around RPTU Kaiserslautern-Landau, BASF SE and partners, and presented at NeurIPS 2025 (Datasets and Benchmarks track). Its motivation is that public TSAD benchmarks rarely contain real chemical-process data, even though the process industry is a major user of anomaly detection. The industrial data come from a running production process at BASF; not every process detail can be disclosed. The pilot- and lab-scale data come from plants where the authors control and document configuration, operation and anomaly events, including the group's batch distillation plant (see [Batch Distillation](batch-distillation.md)).

## Anomalies and labels

The industrial dataset carries expert labels of real anomalies. Pilot and lab datasets document each anomaly event and the operating context, allowing finer analysis of which anomaly types a method detects. The paper explicitly analyses the datasets for the triviality and positional bias that affect older benchmarks.

## Format and access

Download version 1.0.0 from Kaggle. The `noboom` Python package (GitHub) contains loaders, a moving-mean-difference baseline and early/late detection-frequency metrics tailored to process monitoring.

## Known issues

- The industrial part is partly anonymised, limiting domain interpretation.
- As a new benchmark, independent audits are not yet available.

## Citation

```bibtex
@inproceedings{wagner2025noboom,
  title     = {{NoBOOM}: Chemical Process Datasets for Industrial Anomaly Detection},
  author    = {Wagner, Dennis and Hartung, Fabian and Arweiler, Justus and Muraleedharan, Aparna and Jungjohann, Indra and Nair, Arjun and Reithermann, Steffen and Schulz, Ralf and Bortz, Michael and Neider, Daniel and Leitte, Heike and Pfeffinger, Joachim and Mandt, Stephan and Fellenz, Sophie and Katz, Torsten and Jirasek, Fabian and Burger, Jakob and Hasse, Hans and Kloft, Marius},
  booktitle = {Advances in Neural Information Processing Systems (Datasets and Benchmarks Track)},
  year      = {2025}
}
```
