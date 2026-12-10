---
title: Evaluation pitfalls
---

# Evaluation pitfalls

Dataset defects are one source of misleading results; the evaluation protocol is the other. The most consequential issue in recent literature is point adjustment.

## Point adjustment

Point adjustment (PA) was introduced to credit detectors that find part of a long anomalous segment. If any point inside a labelled segment is flagged, every point of that segment is counted as detected. Precision, recall and F1 are then computed on the adjusted predictions.

<figure markdown="span">
  ![How point adjustment expands a single detection](../assets/figures/guide/point-adjustment.png)
  <figcaption>A single alarm inside a labelled segment (top) is expanded to the whole segment by point adjustment (bottom). Recall for that segment jumps from one point to all of it.</figcaption>
</figure>

The problem is that long segments are almost certain to receive at least one random alarm. Kim et al. showed that with point adjustment, random scores and untrained models can match or beat published state-of-the-art results on SMD, SMAP, MSL, SWaT and WADI.

<figure markdown="span">
  ![F1 with and without point adjustment for random alarms](../assets/figures/guide/pa-inflation.png)
  <figcaption>F1 of purely random alarms on a synthetic label vector (20 % anomalous in 12 segments), averaged over 30 draws. With point adjustment, flagging about 1 % of the points at random gives an F1 above 0.9; without it, F1 stays near zero.</figcaption>
</figure>

## What to report instead

- **Point-wise precision, recall and F1**, with the threshold selection described, as a baseline.
- **Threshold-independent, range-aware measures** such as VUS-PR (volume under the precision-recall surface), which TSB-AD recommends after comparing many measures for robustness.
- **Event-wise or range-based measures** when the application cares about detecting each event once, together with a statement of how early or late detections are credited.
- **A random baseline and a trivial baseline** under the same protocol, so that inflation becomes visible.

If point-adjusted F1 is reported for comparison with earlier work, report an unadjusted measure next to it.

## Other pitfalls

- **Threshold tuned on the test set.** Selecting the best threshold per dataset on test labels overstates performance. Use a validation split or report threshold-free measures.
- **Averaging across heterogeneous series.** A mean over series with very different difficulty, such as the 28 machines in [SMD](../datasets/it-operations/smd.md), hides where a method works. Report the distribution.
- **Leakage between train and test.** Some datasets contain anomalies in the training split, or the same entity in both splits. Check each dataset page.
- **Window-based scores** assign one score to a window. State how window scores are mapped back to time points.

## References

- S. Kim, K. Choi, H.-S. Choi, B. Lee and S. Yoon, "Towards a Rigorous Evaluation of Time-series Anomaly Detection", *AAAI*, 2022. [arXiv:2109.05257](https://arxiv.org/abs/2109.05257)
- Q. Liu and J. Paparrizos, "The Elephant in the Room: Towards A Reliable Time-Series Anomaly Detection Benchmark", *NeurIPS Datasets and Benchmarks*, 2024. [OpenReview](https://openreview.net/forum?id=R6kJtWsTGy)
- J. Paparrizos, P. Boniol, T. Palpanas, R. S. Tsay, A. Elmore and M. J. Franklin, "Volume Under the Surface: A New Accuracy Evaluation Measure for Time-Series Anomaly Detection", *PVLDB* 15(11), 2022.
- Barrish and van Vuuren. [OpenReview](https://openreview.net/forum?id=RyMLAr5tFU)
