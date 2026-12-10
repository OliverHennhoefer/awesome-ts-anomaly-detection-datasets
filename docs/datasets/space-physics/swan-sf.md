---
title: "SWAN-SF: Space Weather Analytics for Solar Flares"
short: SWAN-SF
summary: Multivariate time series of photospheric magnetic-field parameters for thousands of solar active regions observed by NASA's SDO/HMI, labelled by the strongest flare in the following 24 hours, with extreme class imbalance.
domain: Space weather
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2020
size: "Hundreds of thousands of multivariate series from 4,075 active regions in 5 temporally disjoint partitions (2010 to 2018); V2: 7,730 regions"
channels: "51 parameters per series (SHARP magnetic-field descriptors and derived features); 182 in V2"
sampling: "12 minutes; 60-step (12 h) observation windows"
anomaly_types: "Major solar flares (M- and X-class) as rare events"
labels: "Flare class (X, M, C, B or flare-quiet) in the 24 h after each window"
anomaly_rate: "Major flares are a small minority (low single-digit percent)"
license: "CC0 (Harvard Dataverse)"
released: "2020 (Scientific Data); SWAN-SF-V2 2026"
source: https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/EBCFKM
paper: https://doi.org/10.1038/s41597-020-0548-x
---

# SWAN-SF: Space Weather Analytics for Solar Flares

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Multivariate time series of photospheric magnetic-field parameters for thousands of solar active regions observed by NASA's SDO/HMI, labelled by the strongest flare in the following 24 hours, with extreme class imbalance.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Space weather |
| Modality | Multivariate |
| Size | Hundreds of thousands of multivariate series from 4,075 active regions in 5 temporally disjoint partitions (2010 to 2018); V2: 7,730 regions |
| Channels | 51 parameters per series (SHARP magnetic-field descriptors and derived features); 182 in V2 |
| Sampling | 12 minutes; 60-step (12 h) observation windows |
| Anomaly types | Major solar flares (M- and X-class) as rare events |
| Labels | Flare class (X, M, C, B or flare-quiet) in the 24 h after each window |
| Anomaly rate | Major flares are a small minority (low single-digit percent) |
| License | CC0 (Harvard Dataverse) |
| Released | 2020 (Scientific Data); SWAN-SF-V2 2026 |
| Links | [Source](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/EBCFKM) · [Paper](https://doi.org/10.1038/s41597-020-0548-x) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Harvard Dataverse, which was not reachable when the figures for this site were generated.

```mermaid
flowchart LR
  O["Observation window<br/>12 h · 60 steps × 51 parameters"] --> G["Gap"] --> P["Prediction window<br/>24 h"]
  P --> L["Label: strongest flare<br/>X · M · C · B · FQ"]
```

## Origin and collection

SWAN-SF was compiled by Rafal Angryk, Petrus Martens, Berkay Aydin and colleagues at Georgia State University from the Space-weather HMI Active Region Patches (SHARP) produced by the Helioseismic and Magnetic Imager on NASA's Solar Dynamics Observatory, combined with flare reports from the GOES satellites. Data from May 2010 to August 2018 were cleaned, gap-filled and split into five partitions that are disjoint in time and balanced in flare activity. SWAN-SF-V2 (2026) extends coverage and parameters.

## Anomalies and labels

Each multivariate series covers twelve hours of one active region and is labelled with the class of the strongest flare in the next 24 hours. For anomaly or rare-event studies, X- and M-class flares are the positive class.

## Format and access

Per partition, tarballs of CSV files (one per series) are available from Harvard Dataverse under CC0. Use the partitions as given to avoid temporal leakage.

## Known issues

- Flare prediction is a forecasting task; framing it as anomaly detection requires stating the class mapping.
- Random splits across partitions leak information because consecutive windows of the same region overlap heavily.
- SWAN-SF is part of mTSBench (as "swan") and of the Pinet et al. audit of multivariate benchmarks.

## Citation

```bibtex
@article{angryk2020swansf,
  title   = {Multivariate time series dataset for space weather data analytics},
  author  = {Angryk, Rafal A. and Martens, Petrus C. and Aydin, Berkay and Kempton, Dustin and Mahajan, Sushant S. and Basodi, Sunitha and Ahmadzadeh, Azim and Cai, Xumin and Filali Boubrahimi, Soukaina and Hamdi, Shah Muhammad and Schuh, Michael A. and Georgoulis, Manolis K.},
  journal = {Scientific Data},
  volume  = {7},
  pages   = {227},
  year    = {2020},
  doi     = {10.1038/s41597-020-0548-x}
}
```
