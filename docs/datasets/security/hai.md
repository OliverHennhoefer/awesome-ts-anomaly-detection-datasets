---
title: HIL-based Augmented ICS Security Dataset (HAI)
short: HAI
summary: One-second process data from a real industrial control testbed (boiler, turbine, water treatment) coupled to a hardware-in-the-loop power plant simulation, with scripted attacks; released in several versions since 2020.
domain: Industrial control systems (security)
modality: Multivariate
provenance: Induced
access: Open
caveat: false
year: 2020
size: "Per version several CSV files; e.g. 21.03: 352 h normal and 112 h with attacks"
channels: "59 (20.07), 78 (21.03), 86 (22.04, 23.05) tags; HAIEnd 23.05 adds 225 internal DCS points"
sampling: "1 second"
anomaly_types: "Attacks on control loops: set-point, sensor and actuator manipulation, with concealment"
labels: "Point-wise attack column (plus per-process attack columns up to 21.03)"
anomaly_rate: "38 (20.07), 50 (21.03), 58 (22.04) and 52 (23.05) attacks"
license: "CC BY-SA 4.0 (repository)"
released: "HAI 1.0 Feb 2020; 20.07, 21.03, 22.04, 23.05"
source: https://github.com/icsdataset/hai
paper: https://www.usenix.org/conference/cset20/presentation/shin
---

# HIL-based Augmented ICS Security Dataset (HAI)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">One-second process data from a real industrial control testbed (boiler, turbine, water treatment) coupled to a hardware-in-the-loop power plant simulation, with scripted attacks; released in several versions since 2020.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Industrial control systems (security) |
| Modality | Multivariate |
| Size | Per version several CSV files; e.g. 21.03: 352 h normal and 112 h with attacks |
| Channels | 59 (20.07), 78 (21.03), 86 (22.04, 23.05) tags; HAIEnd 23.05 adds 225 internal DCS points |
| Sampling | 1 second |
| Anomaly types | Attacks on control loops: set-point, sensor and actuator manipulation, with concealment |
| Labels | Point-wise attack column (plus per-process attack columns up to 21.03) |
| Anomaly rate | 38 (20.07), 50 (21.03), 58 (22.04) and 52 (23.05) attacks |
| License | CC BY-SA 4.0 (repository) |
| Released | HAI 1.0 Feb 2020; 20.07, 21.03, 22.04, 23.05 |
| Links | [Source](https://github.com/icsdataset/hai) · [Paper](https://www.usenix.org/conference/cset20/presentation/shin) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Six HAI tags around the first attacks in HAI 21.03 test1](../../assets/figures/hai/series.png)
  <figcaption>HAI 21.03, file <code>test1</code>: twelve hours around the first attacks. The six tags shown are those whose mean shifts most during attacks relative to their normal variability. Several attacks change only one or two tags, briefly.</figcaption>
</figure>

## Origin and collection

HAI is produced by the Affiliated Institute of ETRI in Korea. Three laboratory processes, each controlled by a different vendor's system, are coupled by a dSPACE hardware-in-the-loop simulation of steam-turbine power generation and pumped-storage hydropower:

```mermaid
flowchart LR
  P1["P1 · Boiler<br/>Emerson Ovation DCS"] <--> P4["P4 · HIL simulation<br/>dSPACE SCALEXIO"]
  P2["P2 · Turbine rotor kit<br/>GE Mark VIe DCS"] <--> P4
  P3["P3 · Water treatment<br/>Siemens S7-300 PLC"] <--> P4
```

Because the HIL model ties the processes together, variables are strongly coupled. Each new version added data points, operating situations and harder attacks; the maintainers estimate that 22.04 is about four times harder than 21.03 by baseline TaPR. **HAIEnd 23.05** records the internal logic of the boiler DCS during the same experiments as HAI 23.05.

## Anomalies and labels

Attacks are executed by manipulating set points, sensor readings or actuator commands of specific control loops, often with concealment so that the operator view looks normal. The `attack` column labels every second during an attack; from 22.04 on, the per-process attack columns were dropped in favour of a documented list of targeted controllers and points.

## Format and access

Clone the repository. Versions 20.07 and 21.03 are gzipped CSVs; from 22.04 the files are stored with Git LFS (`git lfs pull`). The technical manual (`hai_dataset_technical_details.pdf`) documents every tag. The maintainers recommend the **eTaPR** metric for evaluation. A Kaggle mirror is also available.

## Known issues

- Versions differ in tags, attacks and label columns. Always state the exact version and files.
- Some attacks have little visible effect on the recorded tags (by design), which caps achievable recall.
- Attacks are scripted and appear in dedicated test files; train files are attack-free.

## Citation

```bibtex
@inproceedings{shin2020hai,
  title     = {{HAI} 1.0: {HIL}-based Augmented {ICS} Security Dataset},
  author    = {Shin, Hyeok-Ki and Lee, Woomyo and Yun, Jeong-Han and Kim, HyoungChun},
  booktitle = {13th USENIX Workshop on Cyber Security Experimentation and Test (CSET 20)},
  year      = {2020}
}
```
