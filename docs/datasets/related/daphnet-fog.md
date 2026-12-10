---
title: Daphnet Freezing of Gait
short: Daphnet FoG
summary: Acceleration recordings from 10 Parkinson's disease patients walking in a lab, with annotated freezing-of-gait episodes.
domain: Healthcare (wearable sensing)
modality: Multivariate
provenance: Real
access: Open
caveat: true
year: 2010
size: "10 patients, more than 8 hours of recordings"
channels: "9 (3-axis acceleration at ankle, thigh and trunk)"
sampling: "64 Hz"
anomaly_types: "Freezing-of-gait episodes"
labels: "Per sample: 0 outside the experiment, 1 no freeze, 2 freeze"
anomaly_rate: "237 freezing episodes annotated from video"
license: "CC BY 4.0 (UCI)"
released: "2010 (UCI Machine Learning Repository)"
source: https://archive.ics.uci.edu/dataset/245/daphnet+freezing+of+gait
paper: https://doi.org/10.1109/TITB.2009.2036165
---

# Daphnet Freezing of Gait

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Acceleration recordings from 10 Parkinson's disease patients walking in a lab, with annotated freezing-of-gait episodes.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Healthcare (wearable sensing) |
| Modality | Multivariate |
| Size | 10 patients, more than 8 hours of recordings |
| Channels | 9 (3-axis acceleration at ankle, thigh and trunk) |
| Sampling | 64 Hz |
| Anomaly types | Freezing-of-gait episodes |
| Labels | Per sample: 0 outside the experiment, 1 no freeze, 2 freeze |
| Anomaly rate | 237 freezing episodes annotated from video |
| License | CC BY 4.0 (UCI) |
| Released | 2010 (UCI Machine Learning Repository) |
| Links | [Source](https://archive.ics.uci.edu/dataset/245/daphnet+freezing+of+gait) · [Paper](https://doi.org/10.1109/TITB.2009.2036165) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is hosted on the UCI Machine Learning Repository, which was not reachable when these pages were built. The diagram shows the sensor setup.

```mermaid
flowchart LR
  A[Ankle sensor<br/>3 axes] --> D[64 Hz stream<br/>9 channels]
  B[Thigh sensor<br/>3 axes] --> D
  C[Trunk sensor<br/>3 axes] --> D
  E[Video annotation<br/>by physiotherapists] --> F[Label per sample<br/>0, 1 or 2]
  D --> G[Freeze detection]
  F -.->|ground truth| G
```

## Origin and collection

The data was collected in the EU project Daphnet to build a wearable assistant that detects freezing of gait, a symptom of Parkinson's disease in which a patient suddenly cannot move their feet forward. Ten patients performed walking tasks in a lab, such as straight walks, turns and walking through narrow passages, while wearing three acceleration sensors.

## Anomalies and labels

Physiotherapists annotated freezing episodes from synchronised video. Each sample is labelled 0 (not part of the experiment), 1 (no freeze) or 2 (freeze). Two of the ten patients did not experience freezing during the recordings.

## Format and access

One text file per patient and session, with a timestamp in milliseconds, nine acceleration columns and the label. Download from UCI.

## Known issues

- **Univariate conversions.** Barrish and van Vuuren report that the univariate versions used in benchmark collections can produce series that are nearly impossible to solve, because the event is visible only in some axes or in frequency content.
- **Label 0 segments** are not normal data. Drop them, rather than treating them as normal.
- **Patient effects.** Freezing patterns differ strongly between patients; split by patient, not by time within a patient.

## Citation

```bibtex
@article{bachlin2010wearable,
  title   = {Wearable Assistant for {Parkinson's} Disease Patients With the Freezing of Gait Symptom},
  author  = {B{\"a}chlin, Marc and Plotnik, Meir and Roggen, Daniel and Maidan, Inbal and Hausdorff, Jeffrey M. and Giladi, Nir and Tr{\"o}ster, Gerhard},
  journal = {IEEE Transactions on Information Technology in Biomedicine},
  volume  = {14},
  number  = {2},
  pages   = {436--446},
  year    = {2010},
  doi     = {10.1109/TITB.2009.2036165}
}
```
