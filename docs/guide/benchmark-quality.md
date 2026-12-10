---
title: Benchmark quality
---

# Benchmark quality

Whether a dataset is available and whether it is a good benchmark are different questions. A dataset can be valuable for a domain study, for reproducing earlier work or for testing a pipeline, and still be a weak basis for claims that one detector is better than another. This page summarises the defects that recur across the catalog and lists the datasets where they are documented.

## Four common defects

Wu and Keogh (2021) reviewed the most used benchmarks of the time and identified four flaws.

<figure markdown="span">
  ![Anomaly position within series for SMAP/MSL and NAB](../assets/figures/guide/position.png)
  <figcaption>Relative position of labelled anomalies within their series. When anomalies cluster towards the end, a detector can score well by flagging late points, regardless of the signal.</figcaption>
</figure>

**Trivial anomalies.** Many labelled anomalies can be found with a one-line rule, such as a threshold on the value or on its first difference. A benchmark dominated by such cases cannot separate a strong detector from a simple one. Report a trivial baseline alongside any new method.

**Unrealistic anomaly density.** Anomaly detection assumes anomalies are rare. When a quarter or more of the test points are labelled, or anomalous segments are longer than normal ones, the task becomes closer to classification and thresholds tuned on it do not transfer.

**Mislabelled ground truth.** Labels can be missing, shifted in time, too wide, or simply wrong. With few anomalies per series, a single label error changes the score noticeably.

**Run-to-failure bias.** In many series the anomaly sits near the end, because recordings stop after a failure. Location then predicts the label better than behaviour does.

## Anomaly types

Most datasets mix several types of anomaly. The type matters because detectors differ strongly in which ones they find.

<figure markdown="span">
  ![Four common anomaly types](../assets/figures/guide/taxonomy.png)
  <figcaption>Four common anomaly types on a synthetic sine wave. Point anomalies are extreme values; contextual anomalies are normal values at the wrong time; collective anomalies are unusual shapes; level shifts change the regime.</figcaption>
</figure>

## Multivariate benchmarks that are mostly univariate

Many multivariate datasets label events that are visible in a single channel. Pinet et al. audited eight standard multivariate benchmarks (GECCO, MSL, SMAP, PSM, SMD, SWaT, SWAN-SF and WADI) and found almost no labelled segments where the anomaly lies only in the relation between channels. A detector that models each channel separately can therefore do well, and the benchmarks say little about modelling inter-channel structure.

## What the caveat flag means

A dataset page carries a **caveat** tag when a limitation is documented in the literature or found while preparing the page. The flag does not mean the dataset should not be used. It means results on it should be read with the limitation in mind, and ideally reported together with results on a dataset that does not share it.

## Datasets with documented caveats

<!-- BEGIN:caveats -->
| Dataset | Section | Main documented issue |
| --- | --- | --- |
| [C-MAPSS](../datasets/related/nasa-cmapss.md) | Related datasets | Designed for prognostics |
| [CESNET-TimeSeries24 / 26](../datasets/security/cesnet-timeseries.md) | Network and cyber-physical security | No ground truth |
| [CWRU](../datasets/machinery/cwru-bearing.md) | Rotating machinery and mechanical faults | Seeded faults are clean |
| [Daphnet FoG](../datasets/related/daphnet-fog.md) | Related datasets | Univariate conversions |
| [GutenTAG](../datasets/collections/gutentag.md) | Benchmark collections | Published collection artefact |
| [MITDB](../datasets/related/mit-bih-mitdb.md) | Related datasets | Not built as an anomaly benchmark |
| [NAB](../datasets/collections/nab.md) | Benchmark collections | Trivial and mislabelled cases |
| [NASA SMAP & MSL](../datasets/space-physics/nasa-smap-msl.md) | Space, physics and other domains | Not really multivariate |
| [OPSSAT-AD](../datasets/univariate/opssat-ad.md) | Univariate | Curated prevalence |
| [PSM](../datasets/it-operations/psm.md) | IT operations and cloud | High anomaly density |
| [SKAB](../datasets/industrial/skab.md) | Industrial, energy and process control | Short runs with dense anomalies |
| [SMD](../datasets/it-operations/smd.md) | IT operations and cloud | Heterogeneous machines |
| [SMTP](../datasets/related/smtp.md) | Related datasets | No time axis |
| [SVDB](../datasets/related/mit-bih-svdb.md) | Related datasets | Not built as an anomaly benchmark |
| [SWaT](../datasets/security/swat.md) | Network and cyber-physical security | High attack prevalence |
| [TSB-UAD](../datasets/collections/tsb-uad.md) | Benchmark collections | Heterogeneous members |
| [UCR Anomaly Archive](../datasets/collections/ucr-anomaly-archive.md) | Benchmark collections | Structural prior |
| [WADI](../datasets/security/wadi.md) | Network and cyber-physical security | Point-adjustment inflation |
| [Yahoo S5](../datasets/univariate/yahoo-s5.md) | Univariate | Trivial anomalies |
<!-- END:caveats -->

## Good practice

- Report results on several datasets from different domains, not only on one popular benchmark.
- Include trivial baselines (a value threshold, a difference threshold, a random detector) so that readers can see how much of the score is easy.
- Prefer curated or re-labelled versions where they exist, such as the [UCR Anomaly Archive](../datasets/collections/ucr-anomaly-archive.md) or [TSB-AD](../datasets/collections/tsb-ad.md), and state which version you used.
- Use evaluation metrics that do not reward random alarms; see [Evaluation pitfalls](evaluation.md).

## References

- R. Wu and E. J. Keogh, "Current Time Series Anomaly Detection Benchmarks are Flawed and are Creating the Illusion of Progress", *IEEE Transactions on Knowledge and Data Engineering*, 2021. [doi:10.1109/TKDE.2021.3112126](https://doi.org/10.1109/TKDE.2021.3112126) ([preprint](https://arxiv.org/abs/2009.13807))
- Pinet et al., audit of cross-channel anomalies in multivariate benchmarks. [arXiv:2606.02670](https://arxiv.org/abs/2606.02670)
- Barrish and van Vuuren, on curation and label mapping of physiological and other benchmark data. [OpenReview](https://openreview.net/forum?id=RyMLAr5tFU)
