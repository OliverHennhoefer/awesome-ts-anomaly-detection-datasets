---
title: EDEN ISS 2020 Telemetry
short: EDEN ISS 2020
summary: One year of equidistant telemetry from 97 sensors in DLR's EDEN ISS research greenhouse next to the Neumayer III station in Antarctica, a near-closed-loop life-support analogue for space missions.
domain: Controlled-environment agriculture (space analogue)
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2024
size: "97 sensor series × 105,119 points (2020-01-01 to 2020-12-30)"
channels: "97 sensors in five subsystems: AMS-FEG, AMS-SES, ICS, NDS, TCS (air, nutrient delivery, illumination, thermal control)"
sampling: "5 minutes"
anomaly_types: "Operational anomalies in greenhouse subsystems (sensor faults, control deviations, unusual operating periods)"
labels: "No label file; anomalies are discovered and characterised in the accompanying paper"
anomaly_rate: "Not defined in the release"
license: "CC BY 4.0"
released: "2024 (Zenodo v1.0.0)"
source: https://zenodo.org/records/11485183
paper: https://arxiv.org/abs/2406.09825
code: https://gitlab.com/dlr-dw/unraveling-anomalies-in-time
---

# EDEN ISS 2020 Telemetry

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">One year of equidistant telemetry from 97 sensors in DLR's EDEN ISS research greenhouse next to the Neumayer III station in Antarctica, a near-closed-loop life-support analogue for space missions.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Controlled-environment agriculture (space analogue) |
| Modality | Multivariate |
| Size | 97 sensor series × 105,119 points (2020-01-01 to 2020-12-30) |
| Channels | 97 sensors in five subsystems: AMS-FEG, AMS-SES, ICS, NDS, TCS (air, nutrient delivery, illumination, thermal control) |
| Sampling | 5 minutes |
| Anomaly types | Operational anomalies in greenhouse subsystems (sensor faults, control deviations, unusual operating periods) |
| Labels | No label file; anomalies are discovered and characterised in the accompanying paper |
| Anomaly rate | Not defined in the release |
| License | CC BY 4.0 |
| Released | 2024 (Zenodo v1.0.0) |
| Links | [Source](https://zenodo.org/records/11485183) · [Paper](https://arxiv.org/abs/2406.09825) · [Code](https://gitlab.com/dlr-dw/unraveling-anomalies-in-time) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Zenodo. No preview figure has been generated for this page.

```mermaid
flowchart LR
  subgraph EDEN["EDEN ISS greenhouse"]
    FEG["AMS-FEG<br/>Future Exploration<br/>Greenhouse"]
    SES["AMS-SES<br/>Service section"]
    ICS["ICS<br/>Illumination"]
    NDS["NDS<br/>Nutrient delivery"]
    TCS["TCS<br/>Thermal control"]
  end
  EDEN --> D["97 sensor CSVs<br/>5-minute grid, 2020"]
```

## Origin and collection

EDEN ISS is a research greenhouse built by the German Aerospace Center (DLR) and partners to study food production for long-duration space missions. It was deployed in 2018 near the German Neumayer III polar station in Antarctica and operates as an almost closed loop: air, water and nutrients are recirculated. The 2020 dataset covers the third mission year and was published by Rewicki and Vrakking (DLR Institute of Data Science) with Norman (Technion).

## Anomalies and labels

The release itself contains no ground-truth labels. Rewicki et al. (ECML PKDD 2024) apply discord-based detectors (MDI, DAMP) and cluster the detected anomalies into types in univariate and multivariate settings, which documents what kinds of anomalies occur. Use the data for unsupervised detection and characterisation, or derive labels with documented criteria.

## Format and access

`edeniss2020.zip` with one CSV per sensor in subfolders per subsystem, a description file (`edeniss2020.csv`) with units, and a README. The README counts 97 sensors; the per-subsystem table sums to 99, so check against the files.

## Known issues

- Unlabelled: not usable for supervised scoring without additional annotation.
- Five-minute equidistant resampling hides faster dynamics.

## Citation

```bibtex
@inproceedings{rewicki2024unraveling,
  title     = {Unraveling Anomalies in Time: Unsupervised Discovery and Isolation of Anomalous Behavior in Bio-regenerative Life Support System Telemetry},
  author    = {Rewicki, Ferdinand and Gawlikowski, Jakob and Niebling, Julia and Denzler, Joachim},
  booktitle = {Machine Learning and Knowledge Discovery in Databases. Applied Data Science Track (ECML PKDD 2024)},
  series    = {Lecture Notes in Computer Science},
  volume    = {14949},
  pages     = {207--222},
  publisher = {Springer},
  year      = {2024},
  doi       = {10.1007/978-3-031-70378-2_13}
}
```
