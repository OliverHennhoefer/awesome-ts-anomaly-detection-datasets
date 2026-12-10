---
title: TSB-UAD
short: TSB-UAD
summary: An end-to-end univariate benchmark combining public series from 18 datasets with synthetic transformations of them and artificial series built from classification data, evaluated with the VUS measures introduced in a companion paper.
domain: Benchmark collection
modality: Univariate
provenance: Mixed
access: Open
caveat: true
year: 2022
size: "Public series from 18 datasets plus synthetic and artificial families (over ten thousand series in total)"
channels: "1"
sampling: "Source-dependent"
anomaly_types: "Real (public), transformed (synthetic: noise, flattening, duplication, …) and class-based (artificial)"
labels: "Second column of each .out file (0/1 per point)"
anomaly_rate: "Varies widely between sources"
license: "See repository; per-source terms"
released: "2022 (PVLDB)"
source: https://github.com/TheDatumOrg/TSB-UAD
paper: https://www.vldb.org/pvldb/vol15/p1697-paparrizos.pdf
---

# TSB-UAD

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Univariate</span> <span class="ds-tag ds-tag--mixed">Mixed anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">An end-to-end univariate benchmark combining public series from 18 datasets with synthetic transformations of them and artificial series built from classification data, evaluated with the VUS measures introduced in a companion paper.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Benchmark collection |
| Modality | Univariate |
| Size | Public series from 18 datasets plus synthetic and artificial families (over ten thousand series in total) |
| Channels | 1 |
| Sampling | Source-dependent |
| Anomaly types | Real (public), transformed (synthetic: noise, flattening, duplication, …) and class-based (artificial) |
| Labels | Second column of each .out file (0/1 per point) |
| Anomaly rate | Varies widely between sources |
| License | See repository; per-source terms |
| Released | 2022 (PVLDB) |
| Links | [Source](https://github.com/TheDatumOrg/TSB-UAD) · [Paper](https://www.vldb.org/pvldb/vol15/p1697-paparrizos.pdf) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![Examples of the public, synthetic and artificial families](../../assets/figures/tsb-uad/families.png)
  <figcaption>The three families of TSB-UAD, using the example files shipped in the repository: a public ECG record, the same record after a synthetic transformation, and an artificial series built from UCR classification data.</figcaption>
</figure>

## Origin and collection

TSB-UAD was released by John Paparrizos, Yuhao Kang, Paul Boniol, Ruey Tsay, Themis Palpanas and Michael Franklin (PVLDB 2022). It has three parts:

- **Public**: series from 18 existing datasets (for example Yahoo, NAB, KDD21/UCR, MITDB, SVDB, SMD, SensorScope, Daphnet, GHL, Genesis, Occupancy, IOPS, ECG, MGAB, NASA).
- **Synthetic**: public series transformed to change difficulty (added noise, flattened or duplicated segments, changed lengths).
- **Artificial**: series built by concatenating classes from UCR classification datasets, with the minority class labelled as anomalous.

Its evaluation uses **VUS** (Volume Under the Surface), introduced by the same group in a companion PVLDB paper, a threshold-free extension of AUC that tolerates small label misalignments.

## Anomalies and labels

Each `.out` file has two columns: value and label. Labels in the public family are those of the sources.

## Format and access

The repository holds examples; the full data is downloaded from the link in the README.

## Known issues

- **Heterogeneous members.** Member datasets differ widely in label provenance, density and difficulty; aggregating over all of them hides that. Barrish and van Vuuren recommend reporting dataset-level filtering.
- **Superseded.** Largely superseded by [TSB-AD](tsb-ad.md), which applies explicit quality filtering.

## Citation

```bibtex
@article{paparrizos2022tsbuad,
  title   = {{TSB-UAD}: An End-to-End Benchmark Suite for Univariate Time-Series Anomaly Detection},
  author  = {Paparrizos, John and Kang, Yuhao and Boniol, Paul and Tsay, Ruey S. and Palpanas, Themis and Franklin, Michael J.},
  journal = {Proceedings of the VLDB Endowment},
  volume  = {15},
  number  = {8},
  pages   = {1697--1711},
  year    = {2022},
  doi     = {10.14778/3529337.3529354}
}
```
