---
title: "GECCO Industrial Challenge: Drinking Water Quality"
short: GECCO Water Quality
summary: Minute-level water-quality measurements from a German drinking-water supplier, released for the GECCO 2018 and 2019 industrial challenges on online event detection with very low false-alarm tolerance.
domain: Drinking water quality
modality: Multivariate
provenance: Real
access: Open
caveat: false
year: 2018
size: "2018: one 10.8 MB CSV; 2019: chronological train (10.8 MB), test (2.6 MB) and validation (4.5 MB) CSVs"
channels: "Water temperature, chlorine dioxide (two sensors), pH, redox potential, conductivity, turbidity, flow (two sensors)"
sampling: "1 minute"
anomaly_types: "Real water-quality events (changes in water composition) and sensor problems"
labels: "Binary EVENT column per minute"
anomaly_rate: "Low single-digit percent of minutes"
license: "CC BY 4.0"
released: "2018 and 2019 (GECCO conference challenges)"
source: https://zenodo.org/records/3884398
code: https://zenodo.org/records/4304080
---

# GECCO Industrial Challenge: Drinking Water Quality

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">Minute-level water-quality measurements from a German drinking-water supplier, released for the GECCO 2018 and 2019 industrial challenges on online event detection with very low false-alarm tolerance.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Drinking water quality |
| Modality | Multivariate |
| Size | 2018: one 10.8 MB CSV; 2019: chronological train (10.8 MB), test (2.6 MB) and validation (4.5 MB) CSVs |
| Channels | Water temperature, chlorine dioxide (two sensors), pH, redox potential, conductivity, turbidity, flow (two sensors) |
| Sampling | 1 minute |
| Anomaly types | Real water-quality events (changes in water composition) and sensor problems |
| Labels | Binary EVENT column per minute |
| Anomaly rate | Low single-digit percent of minutes |
| License | CC BY 4.0 |
| Released | 2018 and 2019 (GECCO conference challenges) |
| Links | [Source](https://zenodo.org/records/3884398) · [Code](https://zenodo.org/records/4304080) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The data is on Zenodo. No preview figure has been generated for this page.

```mermaid
flowchart LR
  TR["2019 train"] --> TE["2019 test<br/>(intermediate leaderboard)"] --> VA["2019 validation<br/>(final ranking)"]
```

## Origin and collection

The data were supplied by **Thüringer Fernwasserversorgung**, a German bulk drinking-water supplier, through the IMProvT research project, and prepared by the Institute for Data Science, Engineering and Analytics at TH Köln (Moritz, Rehbach, Bartz-Beielstein and colleagues). Each year's challenge at the Genetic and Evolutionary Computation Conference asked participants to flag changes in water quality online while keeping false alarms rare.

## Anomalies and labels

The `EVENT` column marks minutes that domain experts consider part of a water-quality event. Events are real; some correspond to genuine composition changes and some to measurement issues. The 2019 edition uses data from the same station split chronologically into training, test (for an intermediate leaderboard) and validation (final ranking) to reduce overfitting.

## Format and access

Zenodo records with CSV files plus the call for participation, rules and a resource package with baseline code:

- 2018: `1_gecco2018_water_quality.csv`
- 2019: train, test and validation files, and a merged file

## Known issues

- Missing values occur in several sensors and must be handled online.
- Several sensors are near-duplicates (two chlorine dioxide, two flow sensors), which affects multivariate methods.
- GECCO is included in TSB-AD-M and mTSBench; avoid counting it twice.

## Citation

```bibtex
@misc{moritz2018gecco,
  title     = {{GECCO} Industrial Challenge 2018 Dataset: A water quality dataset for the 'Internet of Things: Online Anomaly Detection for Drinking Water Quality' competition},
  author    = {Moritz, Steffen and Rehbach, Frederik and Chandrasekaran, Sowmya and Rebolledo, Margarita and Bartz-Beielstein, Thomas},
  publisher = {Zenodo},
  year      = {2018},
  doi       = {10.5281/zenodo.3884398}
}
```
