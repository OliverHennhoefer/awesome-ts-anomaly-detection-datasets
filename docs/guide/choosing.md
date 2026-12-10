---
title: Choosing a dataset
---

# Choosing a dataset

No single dataset supports every claim. Choose by the question you want to answer, and combine datasets that fail in different ways.

```mermaid
flowchart TD
  A[What do you want to show?] --> B{General detector<br/>quality}
  A --> C{Domain-specific<br/>performance}
  A --> D{Pipeline or<br/>scalability test}
  B --> B1[Curated suite:<br/>TSB-AD, UCR archive,<br/>mTSBench]
  B --> B2[Add a controlled<br/>synthetic set:<br/>GutenTAG, MGAB]
  C --> C1[Pick the domain section<br/>and prefer real or<br/>induced anomalies]
  D --> D1[Large or long data:<br/>CESNET, KPI, TimeEval<br/>collection]
```

## By goal

**Comparing general-purpose detectors.** Use a curated benchmark collection rather than individual popular datasets: [TSB-AD](../datasets/collections/tsb-ad.md) for univariate and multivariate series with cleaned labels, the [UCR Anomaly Archive](../datasets/collections/ucr-anomaly-archive.md) for univariate series with one anomaly each, and [mTSBench](../datasets/collections/mtsbench.md) for multivariate series. Add a synthetic set such as [GutenTAG](../datasets/collections/gutentag.md) to test specific anomaly types in isolation.

**Multivariate methods.** Choose datasets whose anomalies are induced in a known part of a physical system and logged with timing, such as [HAI](../datasets/security/hai.md), [Exathlon](../datasets/it-operations/exathlon.md), [3W](../datasets/industrial/3w.md) or [SKAB](../datasets/industrial/skab.md). Be aware that most standard multivariate benchmarks contain few anomalies that are visible only across channels; see [Benchmark quality](benchmark-quality.md).

**A specific domain.** Use the domain section of the catalog. Real anomalies give the most realistic picture, but labels are often incomplete; induced anomalies give reliable timing but may be easier than natural faults.

**Streaming and online detection.** [NAB](../datasets/collections/nab.md) was designed for it, with a scoring function that rewards early detection. Also consider [AIOps 2018 KPI](../datasets/univariate/aiops-2018-kpi.md) for long univariate streams.

**Fault diagnosis rather than detection.** Datasets with fault classes, such as [TEP](../datasets/industrial/tep.md), [CWRU](../datasets/machinery/cwru-bearing.md) or [PRONTO](../datasets/industrial/pronto.md), support both detection and classification of the fault type.

## Checklist before using a dataset

- Read the **Known issues** section of its page.
- Check the **licence and access terms**, especially for request-only datasets such as [SWaT](../datasets/security/swat.md) and [WADI](../datasets/security/wadi.md), which may not be redistributed.
- Note the **version** you use. Several datasets exist in multiple releases with different labels.
- State how labels were mapped to anomalies when the dataset was not built for anomaly detection.
