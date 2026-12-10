---
title: Industrial Control System Cyber Attack Datasets (UAH)
short: ICS Cyber Attack (UAH)
summary: A family of ICS security datasets from Tommy Morris's group (Mississippi State, later UAH) covering a power-system testbed, gas pipeline and water storage tank control traffic, with labelled attacks and faults.
domain: ICS security (power, gas, water)
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2014
size: "Several independent datasets, from tens of thousands to hundreds of thousands of records each"
channels: "Power system: 128 PMU and relay features; gas pipeline / water tank: Modbus packet and process fields"
sampling: "Event or packet based (not a fixed grid)"
anomaly_types: "Command and response injection, reconnaissance, denial of service, relay setting changes, natural faults"
labels: "Per-record class labels (normal, natural event, attack type)"
anomaly_rate: "High: many attack records by construction"
license: "Public research datasets (see page)"
released: "2014 onward"
source: https://sites.google.com/a/uah.edu/tommy-morris-uah/ics-data-sets
---

# Industrial Control System Cyber Attack Datasets (UAH)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">A family of ICS security datasets from Tommy Morris's group (Mississippi State, later UAH) covering a power-system testbed, gas pipeline and water storage tank control traffic, with labelled attacks and faults.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | ICS security (power, gas, water) |
| Modality | Multivariate |
| Size | Several independent datasets, from tens of thousands to hundreds of thousands of records each |
| Channels | Power system: 128 PMU and relay features; gas pipeline / water tank: Modbus packet and process fields |
| Sampling | Event or packet based (not a fixed grid) |
| Anomaly types | Command and response injection, reconnaissance, denial of service, relay setting changes, natural faults |
| Labels | Per-record class labels (normal, natural event, attack type) |
| Anomaly rate | High: many attack records by construction |
| License | Public research datasets (see page) |
| Released | 2014 onward |
| Links | [Source](https://sites.google.com/a/uah.edu/tommy-morris-uah/ics-data-sets) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The files are distributed from a Google Sites page that was not reachable when the figures for this site were generated.

## Origin and collection

These datasets were produced by Tommy Morris and collaborators at Mississippi State University's Critical Infrastructure Protection Center and later the University of Alabama in Huntsville. They are among the earliest public ICS intrusion datasets and include:

- **Power system datasets** (with Oak Ridge National Laboratory): synchrophasor (PMU) and relay measurements from a transmission testbed under 37 scenarios mixing natural events (faults, line maintenance), no events, and attacks such as relay setting changes and command injection; released as binary, three-class and multi-class variants.
- **Gas pipeline** and **water storage tank** datasets: Modbus traffic and process values from laboratory SCADA systems, with seven attack families (naive and complex malicious response injection, malicious state and parameter command injection, function code injection, denial of service, reconnaissance).
- A later **gas pipeline** dataset with improved realism.

## Anomalies and labels

Each record carries a class label. Records are packets or relay snapshots rather than regularly sampled series, so time-series use requires ordering by time stamp and, often, resampling.

## Format and access

ARFF and CSV files downloadable from the dataset page, grouped by testbed.

## Known issues

- Attack prevalence is high and attacks are often trivially separable by single fields (for example Modbus function codes).
- The power-system data are split into many short scenario files; shuffled versions circulate that destroy the temporal order.
- Check which of the several datasets a paper used; they are frequently all called "the Morris dataset".

## Citation

```bibtex
@inproceedings{morris2014ics,
  title     = {Industrial Control System Traffic Data Sets for Intrusion Detection Research},
  author    = {Morris, Thomas and Gao, Wei},
  booktitle = {Critical Infrastructure Protection VIII (ICCIP 2014)},
  series    = {IFIP Advances in Information and Communication Technology},
  volume    = {441},
  pages     = {65--78},
  publisher = {Springer},
  year      = {2014},
  doi       = {10.1007/978-3-662-45355-1_5}
}
```
