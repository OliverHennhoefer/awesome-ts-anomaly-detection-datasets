---
title: Kitsune Network Attack Dataset
short: Kitsune
summary: Nine network captures from an IP-camera surveillance network and an IoT network, each containing one attack, with 115 incremental per-packet statistics in chronological order.
domain: Network intrusion detection
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2018
size: "9 attack captures, each up to a few million packets"
channels: "115 features per packet (damped incremental statistics over several time windows)"
sampling: "Per packet (irregular)"
anomaly_types: "OS scan, fuzzing, video injection, ARP man-in-the-middle, active wiretap, SSDP flood, SYN DoS, SSL renegotiation, Mirai botnet"
labels: "Per-packet benign / malicious label"
anomaly_rate: "Varies by capture; attacks follow a benign warm-up period"
license: "See UCI page"
released: "2018 (NDSS); UCI Machine Learning Repository"
source: https://archive.ics.uci.edu/dataset/516/kitsune+network+attack
paper: https://arxiv.org/abs/1802.09089
---

# Kitsune Network Attack Dataset

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Nine network captures from an IP-camera surveillance network and an IoT network, each containing one attack, with 115 incremental per-packet statistics in chronological order.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Network intrusion detection |
| Modality | Multivariate |
| Size | 9 attack captures, each up to a few million packets |
| Channels | 115 features per packet (damped incremental statistics over several time windows) |
| Sampling | Per packet (irregular) |
| Anomaly types | OS scan, fuzzing, video injection, ARP man-in-the-middle, active wiretap, SSDP flood, SYN DoS, SSL renegotiation, Mirai botnet |
| Labels | Per-packet benign / malicious label |
| Anomaly rate | Varies by capture; attacks follow a benign warm-up period |
| License | See UCI page |
| Released | 2018 (NDSS); UCI Machine Learning Repository |
| Links | [Source](https://archive.ics.uci.edu/dataset/516/kitsune+network+attack) · [Paper](https://arxiv.org/abs/1802.09089) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is hosted on the UCI Machine Learning Repository, which was not reachable when the figures for this site were generated.

```mermaid
flowchart LR
  P["Raw packets<br/>(pcap)"] --> F["Feature extractor<br/>damped windows: 100 ms … 1 min"]
  F --> X["115 statistics per packet"]
  X --> K["Online detector<br/>(KitNET autoencoders)"]
```

## Origin and collection

The dataset accompanies **Kitsune** (Mirsky et al., NDSS 2018), an online network intrusion detector built from an ensemble of small autoencoders. The authors captured traffic on two networks, a commercial IP-camera video surveillance deployment and an IoT network, and executed one attack per capture. Each capture starts with benign traffic used to train the online detector.

## Anomalies and labels

Every packet carries a label. Packet features are computed incrementally with exponentially damped windows (bandwidth, jitter, packet-size statistics per host, channel and socket), so the feature vector of each packet depends on everything before it. This makes the data a genuine stream rather than a bag of flows.

## Format and access

Per attack: the raw pcap, the 115-feature CSV and a label file. The feature extractor is open source, so new captures can be processed the same way.

## Known issues

- Each capture contains a single attack type in one block; random train/test splits leak information.
- Feature vectors are highly correlated over time; per-packet scoring over-represents long attacks.

## Citation

```bibtex
@inproceedings{mirsky2018kitsune,
  title     = {Kitsune: An Ensemble of Autoencoders for Online Network Intrusion Detection},
  author    = {Mirsky, Yisroel and Doitshman, Tomer and Elovici, Yuval and Shabtai, Asaf},
  booktitle = {Network and Distributed System Security Symposium (NDSS)},
  year      = {2018},
  doi       = {10.14722/ndss.2018.23204}
}
```
