---
title: mTSBench
short: mTSBench
summary: A large benchmark for multivariate TSAD and unsupervised model selection with 344 labelled series from 19 public datasets in 12 domains, 24 detectors and 3 model selectors.
domain: Benchmark collection
modality: Multivariate
provenance: Mixed
access: Open
caveat: false
year: 2025
size: "344 labelled multivariate series (train/val/test files per series)"
channels: "3 to more than 70 depending on the source dataset"
sampling: "Source-dependent"
anomaly_types: "Inherited from the 19 source datasets"
labels: "Point-wise labels from the sources, reformatted"
anomaly_rate: "Source-dependent"
license: "CC BY-NC 4.0 (repository)"
released: "2025 (arXiv)"
source: https://github.com/PLAN-Lab/mTSBench
paper: https://arxiv.org/abs/2506.21550
---

# mTSBench

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">A large benchmark for multivariate TSAD and unsupervised model selection with 344 labelled series from 19 public datasets in 12 domains, 24 detectors and 3 model selectors.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Benchmark collection |
| Modality | Multivariate |
| Size | 344 labelled multivariate series (train/val/test files per series) |
| Channels | 3 to more than 70 depending on the source dataset |
| Sampling | Source-dependent |
| Anomaly types | Inherited from the 19 source datasets |
| Labels | Point-wise labels from the sources, reformatted |
| Anomaly rate | Source-dependent |
| License | CC BY-NC 4.0 (repository) |
| Released | 2025 (arXiv) |
| Links | [Source](https://github.com/PLAN-Lab/mTSBench) · [Paper](https://arxiv.org/abs/2506.21550) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Test series per source dataset in mTSBench](../../assets/figures/mtsbench/composition.png)
  <figcaption>Number of test files per source dataset, from <code>Datasets/data_summary.csv</code> in the repository. The paper reports 344 series; the summary file lists 348 test files.</figcaption>
</figure>

## Origin and collection

mTSBench was created by Xiaona Zhou, Constantin Brif and Ismini Lourentzou (University of Illinois Urbana-Champaign and Sandia National Laboratories). Its main question is model selection: since no detector wins everywhere, can an unsupervised selector pick a good detector for a new series? The benchmark reformats 19 public datasets (from cybersecurity and finance to healthcare, industry and space) into a common train/validation/test layout and evaluates 24 detectors, including two LLM-based ones, plus the selectors MetaOD, FMMS and Orthus.

## Anomalies and labels

Labels and anomaly types are those of the source datasets. The summary file records, per file, the number of point and sequence anomalies.

## Format and access

The prepared train/validation/test CSV files are hosted on Hugging Face (`PLAN-Lab/mTSBench`) and are cloned with Git LFS into `Datasets/`; the GitHub repository holds the detector and selector code and `Datasets/data_summary.csv`.

## Known issues

- Inherits the problems of its members (SMD, SMAP, MSL, PSM and others); see their pages.
- Non-commercial licence on the repository.

## Citation

```bibtex
@article{zhou2025mtsbench,
  title   = {{mTSBench}: Benchmarking Multivariate Time Series Anomaly Detection and Model Selection at Scale},
  author  = {Zhou, Xiaona and Brif, Constantin and Lourentzou, Ismini},
  journal = {arXiv preprint arXiv:2506.21550},
  year    = {2025}
}
```
