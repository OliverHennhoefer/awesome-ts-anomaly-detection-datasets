---
title: Home
hide:
  - navigation
  - toc
---

<div class="ds-hero" markdown>

# Time-series anomaly detection datasets

A curated, documented catalog of public datasets and benchmark suites for time-series anomaly, event and fault detection. Each dataset has one page with its origin, labels, format, known issues and citation, and a preview of the data where it was available.

[Browse datasets](datasets/index.md){ .md-button .md-button--primary }
[Read the benchmark caveats](guide/benchmark-quality.md){ .md-button }

</div>

<!-- BEGIN:stats -->
<div class="ds-stats">
  <div class="ds-stat"><strong>65</strong><span>datasets and suites</span></div>
  <div class="ds-stat"><strong>9</strong><span>domain sections</span></div>
  <div class="ds-stat"><strong>59</strong><span>openly downloadable</span></div>
  <div class="ds-stat"><strong>19</strong><span>with documented caveats</span></div>
</div>
<!-- END:stats -->

## What is in the catalog

<figure markdown="span">
  ![Datasets per section by anomaly provenance](assets/figures/catalog/sections.png)
  <figcaption>Datasets per section, coloured by where the anomalies come from. <em>Real</em>: observed incidents; <em>Induced</em>: attacks or faults injected into a real system; <em>Simulated</em>: anomalies in a simulated process; <em>Synthetic</em>: generated series; <em>Mixed</em>: collections combining several sources.</figcaption>
</figure>

<figure markdown="span">
  ![Release years of the listed datasets](assets/figures/catalog/years.png)
  <figcaption>First public release year, where known. Most datasets were released after 2015, but some widely used sources, such as the MIT-BIH ECG databases, are decades older.</figcaption>
</figure>

## Where to start

<div class="grid cards" markdown>

-   **Benchmark quality**

    ---

    Four common defects of anomaly benchmarks and which datasets they affect.

    [Benchmark quality](guide/benchmark-quality.md)

-   **Evaluation pitfalls**

    ---

    Why point adjustment inflates F1, and which metrics to report instead.

    [Evaluation pitfalls](guide/evaluation.md)

-   **Choosing a dataset**

    ---

    A short decision guide by task, domain and label type.

    [Choosing a dataset](guide/choosing.md)

-   **Comparison table**

    ---

    All datasets in one view: domain, modality, provenance, access and caveats.

    [Comparison table](guide/comparison.md)

</div>

## How to read a dataset page

Every dataset page has the same structure:

1. **Tags** for modality, anomaly provenance, access and a caveat flag.
2. **At a glance**: size, channels, sampling, anomaly types, labels, anomaly rate, licence and links.
3. **A preview** of the data with labelled anomalies shaded in red, or a diagram of the setup when the data could not be accessed.
4. **Origin and collection**, **Anomalies and labels**, **Format and access**, **Known issues** and **Citation**.

Numbers on the pages were taken from the dataset papers and, where the data was available, computed from the files. Corrections are welcome; see [About and contributing](guide/about.md).
