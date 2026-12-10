---
title: Case Western Reserve University Bearing Data (CWRU)
short: CWRU
summary: "The classic bearing-fault vibration dataset: drive-end and fan-end accelerometer recordings of a 2 hp motor with seeded single-point defects of several sizes, under four load levels."
domain: Rotating machinery (bearings)
modality: Multivariate
provenance: Induced
access: Open
caveat: true
year: 2005
size: "About 160 MATLAB files, each roughly 10 seconds (120 k to 480 k samples)"
channels: "Drive-end and fan-end accelerometers, sometimes base accelerometer; motor speed"
sampling: "12 kHz (drive end and fan end) and 48 kHz (drive end)"
anomaly_types: "EDM-seeded faults on inner race, rolling element and outer race (several clock positions); diameters 0.007 to 0.040 inch"
labels: "Per-file fault location, size and load"
anomaly_rate: "Per file (normal baseline files vs. fault files)"
license: "Public download (no explicit licence)"
released: "Bearing Data Center, Case Western Reserve University (mid-2000s)"
source: https://engineering.case.edu/bearingdatacenter/download-data-file
paper: https://doi.org/10.1016/j.ymssp.2015.04.021
---

# Case Western Reserve University Bearing Data (CWRU)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">The classic bearing-fault vibration dataset: drive-end and fan-end accelerometer recordings of a 2 hp motor with seeded single-point defects of several sizes, under four load levels.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Rotating machinery (bearings) |
| Modality | Multivariate |
| Size | About 160 MATLAB files, each roughly 10 seconds (120 k to 480 k samples) |
| Channels | Drive-end and fan-end accelerometers, sometimes base accelerometer; motor speed |
| Sampling | 12 kHz (drive end and fan end) and 48 kHz (drive end) |
| Anomaly types | EDM-seeded faults on inner race, rolling element and outer race (several clock positions); diameters 0.007 to 0.040 inch |
| Labels | Per-file fault location, size and load |
| Anomaly rate | Per file (normal baseline files vs. fault files) |
| License | Public download (no explicit licence) |
| Released | Bearing Data Center, Case Western Reserve University (mid-2000s) |
| Links | [Source](https://engineering.case.edu/bearingdatacenter/download-data-file) · [Paper](https://doi.org/10.1016/j.ymssp.2015.04.021) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The `.mat` files are served from the Case Western website, which was not reachable when the figures for this site were generated.

```mermaid
flowchart LR
  M["2 hp induction motor"] --- DE["Drive-end bearing<br/>(SKF 6205)"]
  M --- FE["Fan-end bearing<br/>(SKF 6203)"]
  DE --- T["Torque transducer"] --- D["Dynamometer<br/>load 0–3 hp"]
```

## Origin and collection

The Case Western Reserve University Bearing Data Center recorded vibration on a test rig consisting of a 2 hp Reliance induction motor, a torque transducer and a dynamometer. Single-point faults were introduced into test bearings by electro-discharge machining and the motor was run at loads of 0 to 3 hp (about 1797 to 1720 rpm). Normal baseline recordings and fault recordings are distributed as individual MATLAB files.

## Anomalies and labels

Each file corresponds to one condition: fault location (inner race, ball, outer race at 3, 6 or 12 o'clock), fault diameter, motor load and the bearing at which the fault sits. For anomaly detection, normal baseline files define normal behaviour and all fault files are anomalous; per-sample labels do not exist.

## Format and access

Download individual `.mat` files from the Bearing Data Center pages. Variable names inside the files encode the record number and sensor (for example `X097_DE_time`).

## Known issues

- **Seeded faults are clean.** EDM defects produce sharper signatures than natural wear, so near-perfect accuracy is common and does not transfer to real degradation.
- **Problematic records.** Smith and Randall's benchmark study found that several records lack the expected fault signatures or contain measurement artefacts, and that some labels are doubtful.
- **Leakage through windowing.** Cutting each file into windows and splitting windows randomly puts the same physical bearing in train and test (Vieira et al.); split by file or by load instead.

## Citation

```bibtex
@article{smith2015cwru,
  title   = {Rolling element bearing diagnostics using the {Case Western Reserve University} data: A benchmark study},
  author  = {Smith, Wade A. and Randall, Robert B.},
  journal = {Mechanical Systems and Signal Processing},
  volume  = {64--65},
  pages   = {100--131},
  year    = {2015},
  doi     = {10.1016/j.ymssp.2015.04.021}
}
```
