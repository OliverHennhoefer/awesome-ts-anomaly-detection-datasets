---
title: MIT-BIH Arrhythmia Database (MITDB)
short: MITDB
summary: Forty-eight half-hour, two-channel ambulatory ECG recordings with about 110,000 beat annotations checked by cardiologists, the reference database for arrhythmia detection.
domain: Healthcare (ECG)
modality: Multivariate
provenance: Real
access: Open
caveat: true
year: 1980
size: "48 records of 30 minutes (about 24 hours in total)"
channels: "2 ECG leads (usually MLII and one of V1, V2, V4 or V5)"
sampling: "360 Hz, 11-bit over a 10 mV range"
anomaly_types: "Non-normal beats (ventricular, supraventricular, bundle branch block, paced and others) and rhythm episodes"
labels: "Beat annotations with type and position, plus rhythm and signal-quality annotations"
anomaly_rate: "Varies widely per record; some records are dominated by abnormal beats"
license: "ODC-By 1.0 (PhysioNet)"
released: "1980; freely available on PhysioNet since 2005"
source: https://physionet.org/content/mitdb/1.0.0/
paper: https://doi.org/10.1109/51.932724
---

# MIT-BIH Arrhythmia Database (MITDB)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Forty-eight half-hour, two-channel ambulatory ECG recordings with about 110,000 beat annotations checked by cardiologists, the reference database for arrhythmia detection.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Healthcare (ECG) |
| Modality | Multivariate |
| Size | 48 records of 30 minutes (about 24 hours in total) |
| Channels | 2 ECG leads (usually MLII and one of V1, V2, V4 or V5) |
| Sampling | 360 Hz, 11-bit over a 10 mV range |
| Anomaly types | Non-normal beats (ventricular, supraventricular, bundle branch block, paced and others) and rhythm episodes |
| Labels | Beat annotations with type and position, plus rhythm and signal-quality annotations |
| Anomaly rate | Varies widely per record; some records are dominated by abnormal beats |
| License | ODC-By 1.0 (PhysioNet) |
| Released | 1980; freely available on PhysioNet since 2005 |
| Links | [Source](https://physionet.org/content/mitdb/1.0.0/) · [Paper](https://doi.org/10.1109/51.932724) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    PhysioNet was not reachable when these pages were built. See the [SVDB page](mit-bih-svdb.md) for an ECG preview with labelled beats in the same format.

```mermaid
flowchart LR
  A[Holter recording<br/>2 leads, 360 Hz] --> B[Automatic beat detection]
  B --> C[Review by two cardiologists]
  C --> D[Beat annotations<br/>N, V, A, L, R, ...]
  D --> E{Label mapping<br/>chosen by the user}
  E -->|N| F[Normal]
  E -->|all others| G[Anomaly]
```

## Origin and collection

The recordings were taken from Holter tapes collected at Beth Israel Hospital in Boston between 1975 and 1979. Of the 48 records, 23 were chosen at random from a larger set of inpatient and outpatient recordings, and 25 were selected to include less common but clinically significant arrhythmias. The database was created by the MIT-BIH group and is distributed by PhysioNet.

## Anomalies and labels

Each beat was annotated independently by two or more cardiologists, and disagreements were resolved. Beat types follow the PhysioNet annotation codes (for example N normal, V premature ventricular contraction, A atrial premature beat, L and R bundle branch block). Anomaly-detection studies usually treat N as normal and all other beat types as anomalous, but the choice varies between papers.

## Format and access

WFDB format (`.dat` signals, `.hea` headers, `.atr` annotations) from PhysioNet, readable with the `wfdb` Python package. TSB-UAD and other collections ship converted univariate versions.

## Known issues

- **Not built as an anomaly benchmark.** State how beat classes map to anomalies.
- **High anomaly density.** Some records (for example those with bundle branch block or paced rhythm) consist mostly of "abnormal" beats; Barrish and van Vuuren recommend filtering records with unreasonably high anomaly density.
- **Patient split.** Beats from the same patient are highly similar; split by record, not by beat.

## Citation

```bibtex
@article{moody2001impact,
  title   = {The Impact of the {MIT-BIH} Arrhythmia Database},
  author  = {Moody, George B. and Mark, Roger G.},
  journal = {IEEE Engineering in Medicine and Biology Magazine},
  volume  = {20},
  number  = {3},
  pages   = {45--50},
  year    = {2001},
  doi     = {10.1109/51.932724}
}
```

PhysioNet also asks users to cite Goldberger et al. (2000), *PhysioBank, PhysioToolkit, and PhysioNet*, Circulation 101(23):e215–e220.
