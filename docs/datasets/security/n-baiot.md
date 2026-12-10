---
title: N-BaIoT
short: N-BaIoT
summary: Network traffic statistics from nine commercial IoT devices in benign operation and after infection with the Mirai and BASHLITE botnets.
domain: IoT network security
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2018
size: "About 7 million instances across 9 devices"
channels: "115 traffic statistics per instance"
sampling: "Per packet snapshot (irregular)"
anomaly_types: "10 attack classes: 5 Mirai (scan, ack, syn, udp, udpplain) and 5 BASHLITE (scan, junk, udp, tcp, combo)"
labels: "Per-file class (benign or attack type), per device"
anomaly_rate: "Attack traffic dominates the instance count"
license: "CC BY 4.0 (UCI)"
released: "2018"
source: https://archive.ics.uci.edu/dataset/442/detection+of+iot+botnet+attacks+n+baiot
paper: https://ieeexplore.ieee.org/document/8399342
---

# N-BaIoT

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Network traffic statistics from nine commercial IoT devices in benign operation and after infection with the Mirai and BASHLITE botnets.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | IoT network security |
| Modality | Multivariate |
| Size | About 7 million instances across 9 devices |
| Channels | 115 traffic statistics per instance |
| Sampling | Per packet snapshot (irregular) |
| Anomaly types | 10 attack classes: 5 Mirai (scan, ack, syn, udp, udpplain) and 5 BASHLITE (scan, junk, udp, tcp, combo) |
| Labels | Per-file class (benign or attack type), per device |
| Anomaly rate | Attack traffic dominates the instance count |
| License | CC BY 4.0 (UCI) |
| Released | 2018 |
| Links | [Source](https://archive.ics.uci.edu/dataset/442/detection+of+iot+botnet+attacks+n+baiot) · [Paper](https://ieeexplore.ieee.org/document/8399342) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is hosted on the UCI Machine Learning Repository, which was not reachable when the figures for this site were generated.

## Origin and collection

N-BaIoT was collected at Ben-Gurion University by infecting nine commercial IoT devices (doorbells, a thermostat, a baby monitor, security cameras and a webcam) with two real botnets, Mirai and BASHLITE, in an isolated lab. Traffic statistics were extracted with the same damped-window feature extractor as [Kitsune](kitsune.md): 23 statistics over five time windows, 115 features per snapshot.

## Anomalies and labels

The detection task in the paper is per device: train a deep autoencoder on benign traffic of one device and flag deviations. Labels are given by the file an instance belongs to (benign, or one of ten attack types).

## Format and access

One folder per device with `benign_traffic.csv` and one CSV per attack type; two devices lack the Mirai files because they could not be infected.

## Known issues

- Attacks are very distinct from benign traffic; near-perfect scores are common and say little about subtle intrusions.
- The files are not continuous time series; instances should not be treated as an equally spaced stream.

## Citation

```bibtex
@article{meidan2018nbaiot,
  title   = {{N-BaIoT}: Network-Based Detection of {IoT} Botnet Attacks Using Deep Autoencoders},
  author  = {Meidan, Yair and Bohadana, Michael and Mathov, Yael and Mirsky, Yisroel and Shabtai, Asaf and Breitenbacher, Dominik and Elovici, Yuval},
  journal = {IEEE Pervasive Computing},
  volume  = {17},
  number  = {3},
  pages   = {12--22},
  year    = {2018},
  doi     = {10.1109/MPRV.2018.03367731}
}
```
