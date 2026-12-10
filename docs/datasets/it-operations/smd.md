---
title: Server Machine Dataset (SMD)
short: SMD
summary: Five weeks of 38 resource metrics from 28 machines of a large Internet company, released with OmniAnomaly and one of the most reported multivariate TSAD benchmarks.
domain: IT operations
modality: Multivariate
provenance: Real
access: Open
caveat: true
year: 2019
size: "28 machines; 708,420 test points in total, training halves of similar size"
channels: "38 metrics per machine (CPU, memory, disk, network, …), min-max scaled"
sampling: "1 minute"
anomaly_types: "Operational incidents on servers, labelled as segments"
labels: "Point-wise test labels plus interpretation labels listing the anomalous metrics per segment"
anomaly_rate: "4.2 % of test points overall; 0.4 % to 15.7 % per machine"
license: "MIT (repository)"
released: "2019, with OmniAnomaly (KDD 2019)"
source: https://github.com/NetManAIOps/OmniAnomaly
paper: https://dl.acm.org/doi/10.1145/3292500.3330672
---

# Server Machine Dataset (SMD)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Five weeks of 38 resource metrics from 28 machines of a large Internet company, released with OmniAnomaly and one of the most reported multivariate TSAD benchmarks.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | IT operations |
| Modality | Multivariate |
| Size | 28 machines; 708,420 test points in total, training halves of similar size |
| Channels | 38 metrics per machine (CPU, memory, disk, network, …), min-max scaled |
| Sampling | 1 minute |
| Anomaly types | Operational incidents on servers, labelled as segments |
| Labels | Point-wise test labels plus interpretation labels listing the anomalous metrics per segment |
| Anomaly rate | 4.2 % of test points overall; 0.4 % to 15.7 % per machine |
| License | MIT (repository) |
| Released | 2019, with OmniAnomaly (KDD 2019) |
| Links | [Source](https://github.com/NetManAIOps/OmniAnomaly) · [Paper](https://dl.acm.org/doi/10.1145/3292500.3330672) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Seven SMD metrics for machine-1-1 with labelled anomalies](../../assets/figures/smd/series.png)
  <figcaption>Test split of <code>machine-1-1</code>: the seven most variable of 38 metrics, with labelled segments shaded. Several metrics move together, and the labelled bursts are visible in more than one channel.</figcaption>
</figure>

## Origin and collection

SMD was collected by the NetMan group at Tsinghua University from a large Internet company and published with **OmniAnomaly** (Su et al., KDD 2019). It covers 28 machines in three groups (`machine-1-*`, `machine-2-*`, `machine-3-*`), each observed for five weeks at one-minute resolution. Every machine is split in half: the first half for training, the second for testing.

## Anomalies and labels

Anomalies in the test halves were labelled by operators, who also listed which metrics were involved in each segment (`interpretation_label/`). Anomaly prevalence differs by a factor of almost 40 between machines.

<figure markdown="span">
  ![Bar chart of test anomaly rate per machine](../../assets/figures/smd/rates.png)
  <figcaption>Share of labelled test points per machine, computed from <code>ServerMachineDataset/test_label/</code>.</figcaption>
</figure>

## Format and access

Plain text files, comma-separated, already normalised: `train/`, `test/`, `test_label/` and `interpretation_label/`, one file per machine. Many libraries (TimeSeAD, TSB-AD, TAB, mTSBench) ship loaders; TSB-AD also redistributes individual channels as univariate series.

## Known issues

- **Heterogeneous machines.** Label quality and difficulty vary strongly across the 28 machines; averaging over all of them hides that some are nearly trivial while others are almost unsolvable.
- **Point-adjustment inflation.** SMD is the textbook example in Kim et al.: with point-adjusted F1, random scores reach results comparable to published deep models.
- **Mostly univariate signatures** (Pinet et al.): labelled segments are typically detectable in individual channels.
- Train halves are not guaranteed anomaly-free.

## Citation

```bibtex
@inproceedings{su2019omnianomaly,
  title     = {Robust Anomaly Detection for Multivariate Time Series through Stochastic Recurrent Neural Network},
  author    = {Su, Ya and Zhao, Youjian and Niu, Chenhao and Liu, Rong and Sun, Wei and Pei, Dan},
  booktitle = {Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery \& Data Mining},
  pages     = {2828--2837},
  year      = {2019},
  doi       = {10.1145/3292500.3330672}
}
```
