---
title: Airbus Helicopter Accelerometer Dataset
short: Airbus Helicopter
summary: One-minute vibration sequences at 1024 Hz from accelerometers on Airbus flight-test helicopters, with a normal-only training set and an unlabelled validation set, released for the 2019/2020 Airbus anomaly detection challenge.
domain: Aerospace (flight-test instrumentation)
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2020
size: "1,677 training and 594 validation sequences of one minute (61,440 samples each); 1.04 GB"
channels: "Accelerometers at various positions and directions (X, Y, Z); each sequence is one sensor channel"
sampling: "1024 Hz"
anomaly_types: "Abnormal sensor behaviour in flight-test measurements"
labels: "Training sequences considered normal; validation labels not provided in the public record"
anomaly_rate: "Not given in the public record; Garcia et al. (2020) report 297 normal and 297 anomalous of the 594 validation sequences"
license: "CC BY-NC-SA 4.0"
released: "2020 (ETH Research Collection); data collected 2018"
source: https://doi.org/10.3929/ethz-b-000415151
paper: https://arxiv.org/abs/2005.07031
---

# Airbus Helicopter Accelerometer Dataset

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">One-minute vibration sequences at 1024 Hz from accelerometers on Airbus flight-test helicopters, with a normal-only training set and an unlabelled validation set, released for the 2019/2020 Airbus anomaly detection challenge.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Aerospace (flight-test instrumentation) |
| Modality | Multivariate |
| Size | 1,677 training and 594 validation sequences of one minute (61,440 samples each); 1.04 GB |
| Channels | Accelerometers at various positions and directions (X, Y, Z); each sequence is one sensor channel |
| Sampling | 1024 Hz |
| Anomaly types | Abnormal sensor behaviour in flight-test measurements |
| Labels | Training sequences considered normal; validation labels not provided in the public record |
| Anomaly rate | Not given in the public record; Garcia et al. (2020) report 297 normal and 297 anomalous of the 594 validation sequences |
| License | CC BY-NC-SA 4.0 |
| Released | 2020 (ETH Research Collection); data collected 2018 |
| Links | [Source](https://doi.org/10.3929/ethz-b-000415151) · [Paper](https://arxiv.org/abs/2005.07031) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The HDF5 file is hosted on the ETH Research Collection, which blocks automated downloads. No preview figure has been generated for this page.

```mermaid
flowchart LR
  H["Flight-test helicopters<br/>accelerometers in X/Y/Z"] --> S["1-minute windows<br/>1024 Hz · 61,440 samples"]
  S --> TR["dftrain<br/>1,677 sequences (normal)"]
  S --> VA["dfvalid<br/>594 sequences (unknown mix)"]
```

## Origin and collection

Airbus SAS released the data, collected in 2018 during helicopter flight tests, to automate the validation of instrumentation data: before engineers analyse test-flight vibration measurements, abnormal sensor behaviour (loose mounting, cable faults, saturation) must be detected. The dataset was published through ETH Zurich (Intelligent Maintenance and Operations Systems group, Olga Fink) and used in an Airbus/ETH anomaly-detection challenge.

## Anomalies and labels

The training set contains only sequences considered normal. The validation set mixes normal and abnormal sequences, and the number of abnormal ones is not disclosed in the public record. Evaluation therefore relies on the challenge's hidden labels or on qualitative analysis. Values were multiplied by a constant factor, so absolute magnitudes are meaningless.

## Format and access

One HDF5 file with two pandas DataFrames, `dftrain` and `dfvalid`, one row per sequence and one column per sample.

## Known issues

- No public validation labels; published scores come from the challenge leaderboard and cannot be reproduced exactly.
- Each sequence is a single channel without sensor position metadata, so cross-sensor reasoning is not possible.
- Non-commercial licence.

## Citation

```bibtex
@misc{airbus2020helicopter,
  title     = {Airbus Helicopter Accelerometer Dataset},
  author    = {{Airbus SAS}},
  publisher = {ETH Zurich Research Collection},
  year      = {2020},
  doi       = {10.3929/ethz-b-000415151}
}

@misc{garcia2020timeseriestoimages,
  title         = {Temporal signals to images: Monitoring the condition of industrial assets with deep learning image processing algorithms},
  author        = {Garcia, Gabriel Rodriguez and Michau, Gabriel and Ducoffe, M{\'e}lanie and Sen Gupta, Jayant and Fink, Olga},
  year          = {2020},
  eprint        = {2005.07031},
  archivePrefix = {arXiv}
}
```
