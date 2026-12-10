---
title: TimeSeAD
short: TimeSeAD
summary: A PyTorch library and benchmark for deep multivariate TSAD with curated loaders for common datasets, dataset-quality diagnostics, recall-consistent metrics and synthetic testbeds.
domain: Benchmark collection (library)
modality: Multivariate
provenance: Mixed
access: Open
caveat: false
year: 2023
size: "Loaders for SMD, SMAP, MSL, SWaT, WADI, Exathlon and others, plus synthetic generators"
channels: "Dataset-dependent"
sampling: "Dataset-dependent"
anomaly_types: "Inherited from datasets; synthetic testbeds with controlled anomaly types"
labels: "Source labels; documented preprocessing fixes"
anomaly_rate: "Dataset-dependent"
license: "See repository"
released: "2023 (TMLR)"
source: https://github.com/wagner-d/TimeSeAD
paper: https://openreview.net/forum?id=iMmsCI0JsS
---

# TimeSeAD

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">A PyTorch library and benchmark for deep multivariate TSAD with curated loaders for common datasets, dataset-quality diagnostics, recall-consistent metrics and synthetic testbeds.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Benchmark collection (library) |
| Modality | Multivariate |
| Size | Loaders for SMD, SMAP, MSL, SWaT, WADI, Exathlon and others, plus synthetic generators |
| Channels | Dataset-dependent |
| Sampling | Dataset-dependent |
| Anomaly types | Inherited from datasets; synthetic testbeds with controlled anomaly types |
| Labels | Source labels; documented preprocessing fixes |
| Anomaly rate | Dataset-dependent |
| License | See repository |
| Released | 2023 (TMLR) |
| Links | [Source](https://github.com/wagner-d/TimeSeAD) · [Paper](https://openreview.net/forum?id=iMmsCI0JsS) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    TimeSeAD is a library; it downloads datasets from their original sources. See the member pages for previews.

## Origin and collection

TimeSeAD was developed by Dennis Wagner, Tobias Michels, Florian Schulz, Arjun Nair, Maja Rudolph and Marius Kloft (RPTU Kaiserslautern-Landau and Bosch) and published in *Transactions on Machine Learning Research* (2023). Besides implementing many deep detectors in one framework, the paper carefully inspects the standard multivariate benchmarks and documents problems that affect results: start-up transients and drifting sensors in SWaT and WADI, the single-continuous-channel nature of SMAP and MSL, and constant or broken channels.

## Anomalies and labels

TimeSeAD keeps the original labels but provides documented preprocessing (dropping transients, removing constant channels) and introduces recall-consistent range-based metrics as an alternative to point adjustment.

## Format and access

`pip install` from the repository; datasets are downloaded on first use. The repository includes a small SMD sample for tests.

## Known issues

- Results depend on the preprocessing options; report them.

## Citation

```bibtex
@article{wagner2023timesead,
  title   = {{TimeSeAD}: Benchmarking Deep Multivariate Time-Series Anomaly Detection},
  author  = {Wagner, Dennis and Michels, Tobias and Schulz, Florian C. F. and Nair, Arjun and Rudolph, Maja and Kloft, Marius},
  journal = {Transactions on Machine Learning Research},
  year    = {2023},
  url     = {https://openreview.net/forum?id=iMmsCI0JsS}
}
```
