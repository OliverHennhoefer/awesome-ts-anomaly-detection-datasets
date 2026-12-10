---
title: Localization Data for Person Activity
short: Localization Person Activity
summary: 3D positions of four wearable tags on five people performing everyday activities, including falls, recorded for an ambient-assisted-living system and often adapted for fall or rare-event detection.
domain: Human activity (ambient assisted living)
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2010
size: "164,860 records from 5 people (5 recordings each)"
channels: "x, y, z coordinates of 4 tags (left ankle, right ankle, belt, chest)"
sampling: "Ultra-wideband localisation system; tags sampled in turn"
anomaly_types: "Falls and related events (falling, lying down, sitting on the ground) among 11 activities"
labels: "Activity label per record; anomaly labels require a mapping (e.g. falling = anomalous)"
anomaly_rate: "Depends on the mapping; falls are a small share of records"
license: "CC BY 4.0 (UCI)"
released: "2010 (UCI Machine Learning Repository)"
source: https://archive.ics.uci.edu/dataset/196/localization+data+for+person+activity
paper: https://doi.org/10.1007/978-3-642-16917-5_18
---

# Localization Data for Person Activity

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">3D positions of four wearable tags on five people performing everyday activities, including falls, recorded for an ambient-assisted-living system and often adapted for fall or rare-event detection.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Human activity (ambient assisted living) |
| Modality | Multivariate |
| Size | 164,860 records from 5 people (5 recordings each) |
| Channels | x, y, z coordinates of 4 tags (left ankle, right ankle, belt, chest) |
| Sampling | Ultra-wideband localisation system; tags sampled in turn |
| Anomaly types | Falls and related events (falling, lying down, sitting on the ground) among 11 activities |
| Labels | Activity label per record; anomaly labels require a mapping (e.g. falling = anomalous) |
| Anomaly rate | Depends on the mapping; falls are a small share of records |
| License | CC BY 4.0 (UCI) |
| Released | 2010 (UCI Machine Learning Repository) |
| Links | [Source](https://archive.ics.uci.edu/dataset/196/localization+data+for+person+activity) · [Paper](https://doi.org/10.1007/978-3-642-16917-5_18) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is hosted on the UCI Machine Learning Repository, which was not reachable when the figures for this site were generated.

## Origin and collection

The data were recorded at the Jožef Stefan Institute in Ljubljana for the Confidence project, which developed a monitoring system for elderly people living independently. Five people wore four ultra-wideband tags (both ankles, belt, chest) and each performed the same scenario five times, walking, sitting, lying, standing up, and falling in several ways.

## Anomalies and labels

Every record has one of eleven activity labels. For anomaly detection, falls (and sometimes "lying down" or "sitting on the ground") are mapped to the anomalous class. A Kaggle refactoring (linked from the awesome list) provides such a mapping.

## Format and access

One text file with sequence name, tag ID, time stamp, date, x, y, z and activity. Tags are sampled in turn, so the four tags must be aligned to form a multivariate series.

## Known issues

- The label mapping is user-defined; report it.
- Scripted scenarios with the same order of activities make positional shortcuts possible.

## Citation

```bibtex
@inproceedings{kaluza2010agent,
  title     = {An Agent-Based Approach to Care in Independent Living},
  author    = {Kalu{\v{z}}a, Bo{\v{s}}tjan and Mirchevska, Violeta and Dovgan, Erik and Lu{\v{s}}trek, Mitja and Gams, Matja{\v{z}}},
  booktitle = {Ambient Intelligence (AmI 2010)},
  series    = {Lecture Notes in Computer Science},
  volume    = {6439},
  pages     = {177--186},
  publisher = {Springer},
  year      = {2010},
  doi       = {10.1007/978-3-642-16917-5_18}
}
```
