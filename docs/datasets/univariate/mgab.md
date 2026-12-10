---
title: Mackey-Glass Anomaly Benchmark (MGAB)
short: MGAB
summary: Ten chaotic Mackey-Glass series of 100,000 points with 100 anomalies inserted so smoothly that they are nearly invisible to the human eye.
domain: Synthetic (chaotic dynamics)
modality: Univariate
provenance: Synthetic
access: Open
caveat: false
year: 2020
size: "10 series × 100,000 points"
channels: "1"
sampling: "Unit time step (integration step size 1)"
anomaly_types: "Temporal discontinuities: a short segment of the trajectory is removed and the ends joined where value and first three derivatives match"
labels: "400-point anomaly window per anomaly; first 256 points flagged as warm-up (is_ignored)"
anomaly_rate: "10 anomalies per series (4 % of points inside anomaly windows)"
license: "CC0 1.0"
released: "2020 (Zenodo, GitHub)"
source: https://zenodo.org/records/3760086
paper: https://link.springer.com/chapter/10.1007/978-3-030-63710-1_13
code: https://github.com/MarkusThill/MGAB
---

# Mackey-Glass Anomaly Benchmark (MGAB)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--synthetic">Synthetic anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Ten chaotic Mackey-Glass series of 100,000 points with 100 anomalies inserted so smoothly that they are nearly invisible to the human eye.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Synthetic (chaotic dynamics) |
| Modality | Univariate |
| Size | 10 series × 100,000 points |
| Channels | 1 |
| Sampling | Unit time step (integration step size 1) |
| Anomaly types | Temporal discontinuities: a short segment of the trajectory is removed and the ends joined where value and first three derivatives match |
| Labels | 400-point anomaly window per anomaly; first 256 points flagged as warm-up (is_ignored) |
| Anomaly rate | 10 anomalies per series (4 % of points inside anomaly windows) |
| License | CC0 1.0 |
| Released | 2020 (Zenodo, GitHub) |
| Links | [Source](https://zenodo.org/records/3760086) · [Paper](https://link.springer.com/chapter/10.1007/978-3-030-63710-1_13) · [Code](https://github.com/MarkusThill/MGAB) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![MGAB series 1 with anomaly windows and a zoom on one anomaly](../../assets/figures/mgab/series.png)
  <figcaption>Series 1 of MGAB. Top: the full series with the ten 400-point anomaly windows. Bottom: zoom on one anomaly; the splice is smooth by construction.</figcaption>
</figure>

## Origin and collection

MGAB was created by Markus Thill and Wolfgang Konen (TH Köln) as a deliberately hard synthetic benchmark. A long trajectory of the Mackey-Glass delay differential equation is integrated with JiTCDDE using the chaotic parameter set τ = 18, n = 10, β = 0.25, γ = 0.1 and constant history h = 0.9, then cut into ten series of length 10⁵.

## Anomalies and labels

Anomalies are created by *removing* a short piece of the trajectory. For a random split point, the procedure searches a window 100 to 200 steps ahead for the point whose value and first three numerical derivatives best match, deletes the segment in between, and joins the two ends. The result is a continuous curve whose local shape is plausible but whose position on the attractor jumps. Finally, uniform noise in [−0.01, 0.01] is added to every point.

Each anomaly is marked with a 400-point window (`is_anomaly`); a detection anywhere inside the window counts as correct. The first 256 points of each series are flagged as `is_ignored` for algorithms that need a warm-up.

## Format and access

`1.csv` … `10.csv` with columns `time`, `value`, `is_anomaly`, `is_ignored`. The generator (`mgab.py`) can produce new benchmarks with adjustable length, number of anomalies and difficulty.

## Known issues

- The anomalies are a single, very specific kind (phase jumps on a chaotic attractor). Good MGAB performance says little about level shifts, spikes or contextual anomalies in operational data.
- The 400-point label windows make point-wise metrics pessimistic; use window- or event-based scoring as the authors intended.
- MGAB is included in TSB-AD-U, so do not report it twice when also using that collection.

## Citation

```bibtex
@inproceedings{thill2020mgab,
  title     = {Time Series Encodings with Temporal Convolutional Networks},
  author    = {Thill, Markus and Konen, Wolfgang and B{\"a}ck, Thomas},
  booktitle = {Bioinspired Optimization Methods and Their Applications (BIOMA 2020)},
  series    = {Lecture Notes in Computer Science},
  volume    = {12438},
  pages     = {161--173},
  publisher = {Springer},
  year      = {2020},
  doi       = {10.1007/978-3-030-63710-1_13}
}
```
