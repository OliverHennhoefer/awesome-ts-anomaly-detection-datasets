---
title: Comparison table
hide:
  - toc
---

# Comparison table

All datasets in one table. **Anomalies** gives the anomaly provenance: *Real* (observed incidents), *Induced* (faults or attacks injected into a real system), *Simulated* (anomalies in a simulated process), *Synthetic* (generated series), *Mixed* (collections of several sources), *Unlabeled* or *Unspecified*. **Access** is *Open* (direct download), *Gated* (licence form), *Login* (account required) or *Request* (approval by the owner). **Caveat** marks datasets with a documented limitation; see [Benchmark quality](benchmark-quality.md).

<!-- BEGIN:table -->
| Dataset | Section | Domain | Modality | Anomalies | Access | Caveat |
| --- | --- | --- | --- | --- | --- | --- |
| [AIOps 2018 KPI](../datasets/univariate/aiops-2018-kpi.md) | Univariate | IT operations | Univariate | Real | Open | — |
| [LEAD1.0](../datasets/univariate/lead.md) | Univariate | Building energy | Univariate | Real | Open | — |
| [MGAB](../datasets/univariate/mgab.md) | Univariate | Synthetic (chaotic dynamics) | Univariate | Synthetic | Open | — |
| [Microsoft Cloud Monitoring](../datasets/univariate/microsoft-cloud-monitoring.md) | Univariate | Cloud telemetry | Univariate | Real | Open | — |
| [OPSSAT-AD](../datasets/univariate/opssat-ad.md) | Univariate | Space operations | Univariate | Real | Open | Yes |
| [Yahoo S5](../datasets/univariate/yahoo-s5.md) | Univariate | Web operations | Univariate | Mixed | Gated | Yes |
| [AIOps 2019 & 2020](../datasets/it-operations/aiops-challenge-2019-2020.md) | IT operations and cloud | IT operations, microservices | Multimodal | Real | Open | — |
| [ASD](../datasets/it-operations/asd.md) | IT operations and cloud | IT operations | Multivariate | Real | Open | — |
| [Exathlon](../datasets/it-operations/exathlon.md) | IT operations and cloud | IT operations (distributed stream processing) | Multivariate | Induced | Open | — |
| [MSDS](../datasets/it-operations/msds.md) | IT operations and cloud | Cloud infrastructure (OpenStack) | Multimodal | Induced | Open | — |
| [PSM](../datasets/it-operations/psm.md) | IT operations and cloud | IT operations | Multivariate | Real | Open | Yes |
| [SMD](../datasets/it-operations/smd.md) | IT operations and cloud | IT operations | Multivariate | Real | Open | Yes |
| [BATADAL](../datasets/security/batadal.md) | Network and cyber-physical security | Water distribution (ICS security) | Multivariate | Simulated | Open | — |
| [CESNET-TimeSeries24 / 26](../datasets/security/cesnet-timeseries.md) | Network and cyber-physical security | Network traffic (ISP) | Multivariate | Unlabeled | Open | Yes |
| [HAI](../datasets/security/hai.md) | Network and cyber-physical security | Industrial control systems (security) | Multivariate | Induced | Open | — |
| [ICS Cyber Attack (UAH)](../datasets/security/ics-cyber-attack.md) | Network and cyber-physical security | ICS security (power, gas, water) | Multivariate | Induced | Open | — |
| [Kitsune](../datasets/security/kitsune.md) | Network and cyber-physical security | Network intrusion detection | Multivariate | Induced | Open | — |
| [N-BaIoT](../datasets/security/n-baiot.md) | Network and cyber-physical security | IoT network security | Multivariate | Induced | Open | — |
| [SWaT](../datasets/security/swat.md) | Network and cyber-physical security | Water treatment (ICS security) | Multivariate | Induced | Request | Yes |
| [WADI](../datasets/security/wadi.md) | Network and cyber-physical security | Water distribution (ICS security) | Multivariate | Induced | Request | Yes |
| [3W](../datasets/industrial/3w.md) | Industrial, energy and process control | Oil and gas production | Multivariate | Mixed | Open | — |
| [Batch Distillation](../datasets/industrial/batch-distillation.md) | Industrial, energy and process control | Chemical process (laboratory scale) | Multivariate | Induced | Open | — |
| [CARE Wind Turbine SCADA](../datasets/industrial/care-wind-turbine.md) | Industrial, energy and process control | Wind energy | Multivariate | Real | Open | — |
| [NoBOOM](../datasets/industrial/noboom.md) | Industrial, energy and process control | Chemical process industry | Multivariate | Mixed | Open | — |
| [PIADE](../datasets/industrial/piade.md) | Industrial, energy and process control | Manufacturing (packaging) | Multivariate | Real | Open | — |
| [PRONTO](../datasets/industrial/pronto.md) | Industrial, energy and process control | Process industry (multiphase flow) | Multimodal | Induced | Open | — |
| [SKAB](../datasets/industrial/skab.md) | Industrial, energy and process control | Industrial testbed (pump loop) | Multivariate | Induced | Open | Yes |
| [TEP](../datasets/industrial/tep.md) | Industrial, energy and process control | Chemical process (simulated) | Multivariate | Simulated | Open | — |
| [Airbus Helicopter](../datasets/machinery/airbus-helicopter.md) | Rotating machinery and mechanical faults | Aerospace (flight-test instrumentation) | Multivariate | Real | Open | — |
| [CWRU](../datasets/machinery/cwru-bearing.md) | Rotating machinery and mechanical faults | Rotating machinery (bearings) | Multivariate | Induced | Open | Yes |
| [Gearbox Faults (LASPI)](../datasets/machinery/laspi-gearbox.md) | Rotating machinery and mechanical faults | Rotating machinery (gearbox) | Multivariate | Induced | Open | — |
| [MetroPT-3](../datasets/machinery/metropt-3.md) | Rotating machinery and mechanical faults | Railway predictive maintenance | Multivariate | Real | Open | — |
| [Rotor & Stator Faults (AMPERE)](../datasets/machinery/ampere-rotor-stator.md) | Rotating machinery and mechanical faults | Rotating machinery (electric motors) | Multivariate | Induced | Open | — |
| [EDEN ISS 2020](../datasets/water-environment/eden-iss-2020.md) | Water and environmental monitoring | Controlled-environment agriculture (space analogue) | Multivariate | Real | Open | — |
| [GECCO Water Quality](../datasets/water-environment/gecco-water-quality.md) | Water and environmental monitoring | Drinking water quality | Multivariate | Real | Open | — |
| [Urban Water Leak Scores](../datasets/water-environment/urban-water-leak-scores.md) | Water and environmental monitoring | Urban water distribution | Multivariate | Real | Open | — |
| [Water Leak Simulations](../datasets/water-environment/water-leak-simulations.md) | Water and environmental monitoring | Water distribution (leak detection) | Multivariate | Induced | Open | — |
| [WDSEventDB](../datasets/water-environment/wdseventdb.md) | Water and environmental monitoring | Water distribution (security and faults) | Multivariate | Induced | Open | — |
| [CATS](../datasets/space-physics/cats.md) | Space, physics and other domains | Simulated system (space-operations style) | Multivariate | Synthetic | Open | — |
| [ESA-AD / ESA-ADB](../datasets/space-physics/esa-ad.md) | Space, physics and other domains | Spacecraft operations | Multivariate | Real | Open | — |
| [Localization Person Activity](../datasets/space-physics/localization-person-activity.md) | Space, physics and other domains | Human activity (ambient assisted living) | Multivariate | Real | Open | — |
| [NASA SMAP & MSL](../datasets/space-physics/nasa-smap-msl.md) | Space, physics and other domains | Spacecraft telemetry | Multivariate | Real | Open | Yes |
| [Particle Accelerator Signals](../datasets/space-physics/particle-accelerator-power.md) | Space, physics and other domains | Physics infrastructure (power electronics) | Multivariate | Real | Open | — |
| [Rate Anomalies](../datasets/space-physics/rate-anomalies.md) | Space, physics and other domains | General (unspecified) | Multivariate | Unspecified | Login | — |
| [SWAN-SF](../datasets/space-physics/swan-sf.md) | Space, physics and other domains | Space weather | Multivariate | Real | Open | — |
| [GutenTAG](../datasets/collections/gutentag.md) | Benchmark collections | Synthetic benchmark generator | Univariate & multivariate | Synthetic | Open | Yes |
| [mTSBench](../datasets/collections/mtsbench.md) | Benchmark collections | Benchmark collection | Multivariate | Mixed | Open | — |
| [NAB](../datasets/collections/nab.md) | Benchmark collections | Benchmark collection (streaming) | Univariate | Mixed | Open | Yes |
| [TAB](../datasets/collections/tab.md) | Benchmark collections | Benchmark collection | Univariate & multivariate | Mixed | Open | — |
| [TimeEval Collection](../datasets/collections/timeeval-collection.md) | Benchmark collections | Benchmark collection | Univariate & multivariate | Mixed | Open | — |
| [TimeSeAD](../datasets/collections/timesead.md) | Benchmark collections | Benchmark collection (library) | Multivariate | Mixed | Open | — |
| [TimeSeriesBench / EasyTSAD](../datasets/collections/timeseriesbench.md) | Benchmark collections | Benchmark collection (univariate, AIOps) | Univariate | Mixed | Open | — |
| [TSB-AD](../datasets/collections/tsb-ad.md) | Benchmark collections | Benchmark collection | Univariate & multivariate | Mixed | Open | — |
| [TSB-UAD](../datasets/collections/tsb-uad.md) | Benchmark collections | Benchmark collection | Univariate | Mixed | Open | Yes |
| [UCR Anomaly Archive](../datasets/collections/ucr-anomaly-archive.md) | Benchmark collections | Benchmark collection (many domains) | Univariate | Mixed | Open | Yes |
| [C-MAPSS](../datasets/related/nasa-cmapss.md) | Related datasets | Aerospace (engine health) | Multivariate | Simulated | Open | Yes |
| [CalIt2](../datasets/related/calit2.md) | Related datasets | Urban and building events | Multivariate | Real | Open | — |
| [Credit Card Fraud](../datasets/related/credit-card-fraud.md) | Related datasets | Finance (card payments) | Tabular sequence | Real | Login | — |
| [Daphnet FoG](../datasets/related/daphnet-fog.md) | Related datasets | Healthcare (wearable sensing) | Multivariate | Real | Open | Yes |
| [Metro Traffic](../datasets/related/metro-interstate-traffic.md) | Related datasets | Traffic | Multivariate | Unlabeled | Open | — |
| [MITDB](../datasets/related/mit-bih-mitdb.md) | Related datasets | Healthcare (ECG) | Multivariate | Real | Open | Yes |
| [NYC Taxi](../datasets/related/nyc-taxi.md) | Related datasets | Urban mobility | Univariate | Real | Login | — |
| [PaySim](../datasets/related/paysim.md) | Related datasets | Finance (mobile money) | Tabular sequence | Synthetic | Open | — |
| [SMTP](../datasets/related/smtp.md) | Related datasets | Network security | Tabular | Induced | Open | Yes |
| [SVDB](../datasets/related/mit-bih-svdb.md) | Related datasets | Healthcare (ECG) | Multivariate | Real | Open | Yes |
<!-- END:table -->
