---
title: Skoltech Anomaly Benchmark (SKAB)
short: SKAB
summary: Short multivariate runs from a water-circulation testbed at Skoltech in which valves are closed, the rotor is unbalanced or cavitation is provoked, with both outlier and change-point markups and an evaluation toolkit.
domain: Industrial testbed (pump loop)
modality: Multivariate
provenance: Induced
access: Open
caveat: true
year: 2020
size: "34 anomalous runs (~1,100 steps each) plus one anomaly-free run"
channels: "8 sensors: two accelerometers (RMS), motor current, voltage, motor temperature, fluid temperature, pressure, flow rate"
sampling: "About 1 second"
anomaly_types: "Valve closing at pump inlet (valve1) and outlet (valve2); fluid leaks and additions, rotor imbalance, cavitation, warm-water supply (other)"
labels: "Point-wise anomaly column plus change-point column for collective anomalies"
anomaly_rate: "34.9 % of points across the 34 runs"
license: "GPL-3.0 (repository)"
released: "2020 (v0.9)"
source: https://github.com/waico/SKAB
paper: https://doi.org/10.34740/KAGGLE/DSV/1693952
---

# Skoltech Anomaly Benchmark (SKAB)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--induced">Induced anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Short multivariate runs from a water-circulation testbed at Skoltech in which valves are closed, the rotor is unbalanced or cavitation is provoked, with both outlier and change-point markups and an evaluation toolkit.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Industrial testbed (pump loop) |
| Modality | Multivariate |
| Size | 34 anomalous runs (~1,100 steps each) plus one anomaly-free run |
| Channels | 8 sensors: two accelerometers (RMS), motor current, voltage, motor temperature, fluid temperature, pressure, flow rate |
| Sampling | About 1 second |
| Anomaly types | Valve closing at pump inlet (valve1) and outlet (valve2); fluid leaks and additions, rotor imbalance, cavitation, warm-water supply (other) |
| Labels | Point-wise anomaly column plus change-point column for collective anomalies |
| Anomaly rate | 34.9 % of points across the 34 runs |
| License | GPL-3.0 (repository) |
| Released | 2020 (v0.9) |
| Links | [Source](https://github.com/waico/SKAB) · [Paper](https://doi.org/10.34740/KAGGLE/DSV/1693952) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![All eight SKAB sensors for run valve1/1](../../assets/figures/skab/series.png)
  <figcaption>Run <code>valve1/1</code>: all eight sensors. The shaded span is the labelled anomaly (valve closed); dashed lines mark the annotated change points.</figcaption>
</figure>

## Origin and collection

SKAB was built at the Skolkovo Institute of Science and Technology by Iurii Katser and Vyacheslav Kozitsin on a testbed consisting of a water tank, a centrifugal pump driven by an electric motor, valves and a circulation loop. Each CSV file is one experiment: the system runs normally, an anomaly is introduced, and in most runs the system is then returned to normal.

## Anomalies and labels

SKAB has two markups. The `anomaly` column marks every point of the anomalous period (outlier-detection view), and the `changepoint` column marks the boundaries (change-point view). The `other` folder documents the cause of each run: simulated fluid leaks and additions, five rotor-imbalance profiles (sharp, linear, step, Dirac, exponential), slow and sudden water increases, draining until cavitation, two-phase inflow, and warm water supply.

<figure markdown="span">
  ![Share of labelled points per run](../../assets/figures/skab/rates.png)
  <figcaption>Share of labelled points per run, by folder. Computed from the released CSV files.</figcaption>
</figure>

## Format and access

Semicolon-separated CSV files under `data/{anomaly-free,valve1,valve2,other}/` with `datetime`, the eight sensors, `anomaly` and `changepoint`. Evaluation utilities are provided via the authors' `tsad` package; leaderboards exist for both views.

## Known issues

- **Short runs with dense anomalies.** About 35 % of all points are labelled, and each run holds a single long anomaly. This is a change-point setting rather than a rare-event one.
- **Induced testbed faults** only; no real plant noise.
- The early v0.9 leaderboard evaluated training and test data together; the maintainers now report a test-only leaderboard. Do not compare against the old numbers.
- The announced v1.0 expansion (300+ files) has not shipped because the testbed went under repair.

## Citation

```bibtex
@misc{katser2020skab,
  title        = {Skoltech Anomaly Benchmark ({SKAB})},
  author       = {Katser, Iurii D. and Kozitsin, Vyacheslav O.},
  year         = {2020},
  publisher    = {Kaggle},
  howpublished = {\url{https://www.kaggle.com/dsv/1693952}},
  doi          = {10.34740/KAGGLE/DSV/1693952}
}
```
