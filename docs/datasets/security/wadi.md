---
title: Water Distribution (WADI)
short: WADI
summary: Data from SUTD's water distribution testbed, an extension of SWaT with 123 sensors and actuators, recorded over 14 days of normal operation and 2 days with attacks.
domain: Water distribution (ICS security)
modality: Multivariate
provenance: Induced
access: Request
caveat: true
year: 2017
size: "16 days at 1 Hz (about 1.2 M training and 173 k test rows)"
channels: "123 sensors and actuators across three sub-processes"
sampling: "1 second"
anomaly_types: "Attacks that manipulate valves, pumps and sensor readings to cause leaks, overflow or supply disruption"
labels: "Attack table with start and end times; point labels derived from it"
anomaly_rate: "About 6 % of test points (15 attacks)"
license: "Research use under SUTD iTrust data agreement"
released: "2017 (CySWater); request-based download"
source: https://itrust.sutd.edu.sg/itrust-labs-home/itrust-labs_wadi/
paper: https://doi.org/10.1145/3055366.3055375
---

# Water Distribution (WADI)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-request">On request</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Data from SUTD's water distribution testbed, an extension of SWaT with 123 sensors and actuators, recorded over 14 days of normal operation and 2 days with attacks.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Water distribution (ICS security) |
| Modality | Multivariate |
| Size | 16 days at 1 Hz (about 1.2 M training and 173 k test rows) |
| Channels | 123 sensors and actuators across three sub-processes |
| Sampling | 1 second |
| Anomaly types | Attacks that manipulate valves, pumps and sensor readings to cause leaks, overflow or supply disruption |
| Labels | Attack table with start and end times; point labels derived from it |
| Anomaly rate | About 6 % of test points (15 attacks) |
| License | Research use under SUTD iTrust data agreement |
| Released | 2017 (CySWater); request-based download |
| Links | [Source](https://itrust.sutd.edu.sg/itrust-labs-home/itrust-labs_wadi/) · [Paper](https://doi.org/10.1145/3055366.3055375) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    WADI is released by iTrust on request under a data agreement that does not allow redistribution, so this site shows no plots of the data.

```mermaid
flowchart LR
  P1["P1 · Primary supply<br/>raw water tanks"] --> P2["P2 · Secondary grid<br/>elevated reservoir,<br/>consumer tanks"]
  P2 --> P3["P3 · Return water"]
  P3 --> P1
```

## Origin and collection

WADI was built by iTrust at SUTD as a distribution counterpart to [SWaT](swat.md). It takes treated water from SWaT and distributes it through elevated reservoirs to consumer tanks, with a return path. The dataset records 14 days of normal operation followed by 2 days in which 15 attacks were executed.

## Anomalies and labels

Attacks aim at physical outcomes such as draining a reservoir, overflowing a consumer tank or causing pipe bursts, by forcing actuators or spoofing sensors. The original release lists attack intervals; most loaders turn these into per-second labels. A second release (WADI.A2) corrected issues of the first and added explicit labels.

## Format and access

Request access through the [iTrust dataset form](https://itrust.sutd.edu.sg/itrust-labs_datasets/). Data arrives as CSV with a date and time column per row.

## Known issues

- A multi-hour **start-up transient** at the beginning of the training data.
- In the A2 release, the training series has a **discontinuity** where it was stitched together.
- Some channels are **rescaled** between training and test (for example `2B_AIT_002_PV`), and several channels are constant or missing for long stretches.
- **Point-adjustment inflation** is strong, as for SWaT.

## Citation

```bibtex
@inproceedings{ahmed2017wadi,
  title     = {{WADI}: A Water Distribution Testbed for Research in the Design of Secure Cyber Physical Systems},
  author    = {Ahmed, Chuadhry Mujeeb and Palleti, Venkata Reddy and Mathur, Aditya P.},
  booktitle = {Proceedings of the 3rd International Workshop on Cyber-Physical Systems for Smart Water Networks (CySWATER '17)},
  pages     = {25--28},
  year      = {2017},
  doi       = {10.1145/3055366.3055375}
}
```
