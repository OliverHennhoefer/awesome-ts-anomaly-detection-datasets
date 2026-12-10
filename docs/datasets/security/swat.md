---
title: Secure Water Treatment (SWaT)
short: SWaT
summary: Sensor and actuator data from a six-stage water treatment testbed at SUTD, recorded during seven days of normal operation and four days with dozens of executed cyber-physical attacks.
domain: Water treatment (ICS security)
modality: Multivariate
provenance: Induced
access: Request
caveat: true
year: 2016
size: "11 days at 1 Hz (about 946 k rows); later campaigns released separately"
channels: "51 sensors and actuators (flow, level, conductivity, pH, ORP, pressure; pumps, valves)"
sampling: "1 second"
anomaly_types: "Single- and multi-stage attacks spoofing sensors or forcing actuators"
labels: "Normal / Attack per second; attack list with start, end, target and intent"
anomaly_rate: "About 12 % of test points (2015 run)"
license: "Research use under SUTD iTrust data agreement"
released: "2016 (CRITIS); request-based download"
source: https://itrust.sutd.edu.sg/itrust-labs-home/itrust-labs_swat/
paper: https://link.springer.com/chapter/10.1007/978-3-319-71368-7_8
---

# Secure Water Treatment (SWaT)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-request">On request</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Sensor and actuator data from a six-stage water treatment testbed at SUTD, recorded during seven days of normal operation and four days with dozens of executed cyber-physical attacks.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Water treatment (ICS security) |
| Modality | Multivariate |
| Size | 11 days at 1 Hz (about 946 k rows); later campaigns released separately |
| Channels | 51 sensors and actuators (flow, level, conductivity, pH, ORP, pressure; pumps, valves) |
| Sampling | 1 second |
| Anomaly types | Single- and multi-stage attacks spoofing sensors or forcing actuators |
| Labels | Normal / Attack per second; attack list with start, end, target and intent |
| Anomaly rate | About 12 % of test points (2015 run) |
| License | Research use under SUTD iTrust data agreement |
| Released | 2016 (CRITIS); request-based download |
| Links | [Source](https://itrust.sutd.edu.sg/itrust-labs-home/itrust-labs_swat/) · [Paper](https://link.springer.com/chapter/10.1007/978-3-319-71368-7_8) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    SWaT is released by iTrust on request under a data agreement that does not allow redistribution, so this site shows no plots of the data.

```mermaid
flowchart LR
  P1["P1<br/>Raw water intake"] --> P2["P2<br/>Chemical dosing"]
  P2 --> P3["P3<br/>Ultrafiltration"]
  P3 --> P4["P4<br/>Dechlorination (UV)"]
  P4 --> P5["P5<br/>Reverse osmosis"]
  P5 --> P6["P6<br/>RO permeate storage,<br/>backwash"]
```

## Origin and collection

SWaT is a scaled-down but complete water treatment plant built by the iTrust Centre for Research in Cyber Security at the Singapore University of Technology and Design. Each of its six stages is controlled by its own PLC with a SCADA layer on top. The widely used 2015 dataset covers eleven days of continuous operation; during the last four, the team executed attacks through the network layer. iTrust has since run further campaigns (for example in 2017 and 2019) that are released separately.

## Anomalies and labels

Attacks target one or several stages, for example spoofing a level sensor so that a tank overflows or opening a valve out of sequence. The label column marks every second during an attack, and an accompanying list documents each attack's target, intended effect and timing.

## Format and access

Request access through the [iTrust dataset form](https://itrust.sutd.edu.sg/itrust-labs_datasets/). Data arrives as CSV/XLSX per run, with network traffic captures available separately.

## Known issues

- The training period begins with a **start-up transient** of several hours while the plant fills; most papers drop it, but the exact cut varies.
- Several sensors drift or are recalibrated between training and test (for example `AIT201`), so a model of the training data flags normal test behaviour.
- **High attack prevalence** (about 12 % of test seconds) and long attacks make **point-adjusted F1 strongly inflated** (Kim et al.).
- Some attacks have no visible effect in the recorded data, capping recall.
- Pinet et al. find that labelled segments are mostly detectable in single channels.

## Citation

```bibtex
@inproceedings{goh2016swat,
  title     = {A Dataset to Support Research in the Design of Secure Water Treatment Systems},
  author    = {Goh, Jonathan and Adepu, Sridhar and Junejo, Khurum Nazir and Mathur, Aditya},
  booktitle = {Critical Information Infrastructures Security (CRITIS 2016)},
  series    = {Lecture Notes in Computer Science},
  volume    = {10242},
  pages     = {88--99},
  publisher = {Springer},
  year      = {2017},
  doi       = {10.1007/978-3-319-71368-7_8}
}
```
