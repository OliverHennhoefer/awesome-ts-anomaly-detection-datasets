---
title: CalIt2 Building People Counts
short: CalIt2
summary: Two streams of door counts (in and out) at the main entrance of the CalIt2 building at UC Irvine, every 30 minutes over 15 weeks, with a list of scheduled building events as ground truth.
domain: Urban and building events
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2006
size: "10,080 rows (2 streams × 5,040 half-hour counts)"
channels: "2 (inflow and outflow counts)"
sampling: "30 minutes"
anomaly_types: "Unusual building occupancy caused by scheduled events (conferences, talks, meetings)"
labels: "Separate list of event dates and start and end times"
anomaly_rate: "Event-dependent; a minority of days"
license: "CC BY 4.0 (UCI)"
released: "2006 (UCI Machine Learning Repository)"
source: https://archive.ics.uci.edu/dataset/156/calit2+building+people+counts
paper: https://doi.org/10.1145/1150402.1150428
---

# CalIt2 Building People Counts

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Two streams of door counts (in and out) at the main entrance of the CalIt2 building at UC Irvine, every 30 minutes over 15 weeks, with a list of scheduled building events as ground truth.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Urban and building events |
| Modality | Multivariate |
| Size | 10,080 rows (2 streams × 5,040 half-hour counts) |
| Channels | 2 (inflow and outflow counts) |
| Sampling | 30 minutes |
| Anomaly types | Unusual building occupancy caused by scheduled events (conferences, talks, meetings) |
| Labels | Separate list of event dates and start and end times |
| Anomaly rate | Event-dependent; a minority of days |
| License | CC BY 4.0 (UCI) |
| Released | 2006 (UCI Machine Learning Repository) |
| Links | [Source](https://archive.ics.uci.edu/dataset/156/calit2+building+people+counts) · [Paper](https://doi.org/10.1145/1150402.1150428) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is hosted on the UCI Machine Learning Repository, which was not reachable when these pages were built. The diagram shows the structure of the data.

```mermaid
flowchart LR
  A[Optical door counter<br/>main entrance] --> B[Inflow count<br/>per 30 min]
  A --> C[Outflow count<br/>per 30 min]
  D[Building event calendar] --> E[Event intervals]
  B --> F[Count model with<br/>weekly and daily pattern]
  C --> F
  F --> G[Detected unusual<br/>occupancy]
  E -.->|ground truth| G
```

## Origin and collection

An optical sensor at the main door of the CalIt2 building at the University of California, Irvine counted people entering and leaving the building. The data covers 15 weeks in 2005 and was used by Ihler, Hutchins and Smyth to develop an event detector based on time-varying Poisson processes. Counts follow strong daily and weekly patterns, which makes deviations caused by events visible.

## Anomalies and labels

The labels are an external calendar of scheduled events held in the building, given as date with start and end time. An event is expected to raise the count above the routine level. The calendar does not cover every unusual situation (for example unscheduled gatherings or sensor faults), so it is better treated as a partial ground truth.

## Format and access

Two text files from UCI: one with the counts (stream id, date, time, count) and one with the event list. The flow direction is encoded in the stream id. The companion Dodgers loop-sensor dataset from the same paper uses the same structure.

## Known issues

- **Partial labels.** The event calendar is not a complete list of anomalies; unmatched detections are not necessarily false positives.
- **Small and regular.** Fifteen weeks of strongly periodic counts make the task easier than modern multivariate benchmarks.

## Citation

```bibtex
@inproceedings{ihler2006adaptive,
  title     = {Adaptive Event Detection with Time-Varying {Poisson} Processes},
  author    = {Ihler, Alexander and Hutchins, Jon and Smyth, Padhraic},
  booktitle = {Proceedings of the 12th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining},
  pages     = {207--216},
  year      = {2006},
  doi       = {10.1145/1150402.1150428}
}
```
