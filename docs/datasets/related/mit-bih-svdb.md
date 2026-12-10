---
title: MIT-BIH Supraventricular Arrhythmia Database (SVDB)
short: SVDB
summary: Seventy-eight half-hour, two-channel ECG recordings chosen to add supraventricular arrhythmia examples to the MIT-BIH Arrhythmia Database.
domain: Healthcare (ECG)
modality: Multivariate
provenance: Real
access: Open
caveat: true
year: 1990
size: "78 records of 30 minutes"
channels: "2 ECG leads"
sampling: "128 Hz"
anomaly_types: "Supraventricular and ventricular ectopic beats and other non-normal beats"
labels: "Beat annotations (type and position)"
anomaly_rate: "Varies widely per record"
license: "ODC-By 1.0 (PhysioNet)"
released: "1990; distributed by PhysioNet"
source: https://physionet.org/content/svdb/1.0.0/
paper: https://doi.org/10.1109/CIC.1990.144257
---

# MIT-BIH Supraventricular Arrhythmia Database (SVDB)

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Multivariate</span> <span class="ds-tag ds-tag--real">Real anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span> <span class="ds-tag ds-tag--caveat">Benchmark caveat</span></div>

<p class="ds-lede">Seventy-eight half-hour, two-channel ECG recordings chosen to add supraventricular arrhythmia examples to the MIT-BIH Arrhythmia Database.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Healthcare (ECG) |
| Modality | Multivariate |
| Size | 78 records of 30 minutes |
| Channels | 2 ECG leads |
| Sampling | 128 Hz |
| Anomaly types | Supraventricular and ventricular ectopic beats and other non-normal beats |
| Labels | Beat annotations (type and position) |
| Anomaly rate | Varies widely per record |
| License | ODC-By 1.0 (PhysioNet) |
| Released | 1990; distributed by PhysioNet |
| Links | [Source](https://physionet.org/content/svdb/1.0.0/) · [Paper](https://doi.org/10.1109/CIC.1990.144257) |

</div>
<!-- END:facts -->

<figure markdown="span">
  ![SVDB record 805 with labelled beats](../../assets/figures/mit-bih-svdb/series.png)
  <figcaption>Record 805 in the univariate form distributed by TSB-UAD (<code>MBA_ECG805</code>). Top: the full series; bottom: a zoom around labelled non-normal beats.</figcaption>
</figure>

## Origin and collection

MITDB contains relatively few examples of supraventricular arrhythmias. To fill that gap, the MIT-BIH group selected 78 half-hour excerpts from Holter recordings that contain such arrhythmias. The database was described by Greenwald, Patil and Mark and is distributed by PhysioNet.

## Anomalies and labels

Beat annotations follow the PhysioNet beat codes. The annotation process differs from MITDB's multi-cardiologist review; check the PhysioNet page for its details before relying on fine-grained beat classes. Anomaly-detection uses typically treat normal beats as normal and all other beat types as anomalies. TSB-UAD's "MBA" series are derived from SVDB records.

## Format and access

WFDB format from PhysioNet, readable with the `wfdb` Python package. Univariate versions with per-sample labels are included in TSB-UAD.

## Known issues

- **Not built as an anomaly benchmark.** State the label mapping.
- **Different annotation process** from MITDB; do not assume the same label quality.
- **High anomaly density** in some records; Barrish and van Vuuren recommend filtering such records.

## Citation

```bibtex
@inproceedings{greenwald1990improved,
  title     = {Improved Detection and Classification of Arrhythmias in Noise-Corrupted Electrocardiograms Using Contextual Information},
  author    = {Greenwald, Scott D. and Patil, Ramesh S. and Mark, Roger G.},
  booktitle = {Proceedings Computers in Cardiology 1990},
  pages     = {461--464},
  year      = {1990},
  doi       = {10.1109/CIC.1990.144257}
}
```

PhysioNet also asks users to cite Goldberger et al. (2000), *PhysioBank, PhysioToolkit, and PhysioNet*, Circulation 101(23):e215–e220.
