---
title: PaySim
short: PaySim
summary: A simulator of mobile-money transactions calibrated on real logs from an African mobile-money service, with a pre-generated set of 6.4 million transactions labelled for fraud.
domain: Finance (mobile money)
modality: Tabular sequence
provenance: Synthetic
access: Open
caveat: false
year: 2016
size: "About 6.36 million transactions over 744 hourly steps (30 days)"
channels: "11 columns (step, type, amount, origin and destination accounts and balances, fraud flags)"
sampling: "Event log; step = 1 hour"
anomaly_types: "Simulated fraud (account takeover followed by transfer and cash-out)"
labels: "isFraud and isFlaggedFraud per transaction"
anomaly_rate: "About 0.13 % fraudulent"
license: "Simulator: GPL-3.0 (GitHub); Kaggle data: CC BY-SA 4.0"
released: "2016 (EMSS); Kaggle data set PaySim1"
source: https://github.com/BBQtime/Synthetic-Financial-Datasets-For-Fraud-Detection
---

# PaySim

<!-- BEGIN:facts -->
<div class="ds-tags"><span class="ds-tag">Tabular sequence</span> <span class="ds-tag ds-tag--synthetic">Synthetic anomalies</span> <span class="ds-tag ds-tag--access-open">Open access</span></div>

<p class="ds-lede">A simulator of mobile-money transactions calibrated on real logs from an African mobile-money service, with a pre-generated set of 6.4 million transactions labelled for fraud.</p>

<div class="ds-facts" markdown>

| At a glance | |
| --- | --- |
| Domain | Finance (mobile money) |
| Modality | Tabular sequence |
| Size | About 6.36 million transactions over 744 hourly steps (30 days) |
| Channels | 11 columns (step, type, amount, origin and destination accounts and balances, fraud flags) |
| Sampling | Event log; step = 1 hour |
| Anomaly types | Simulated fraud (account takeover followed by transfer and cash-out) |
| Labels | isFraud and isFlaggedFraud per transaction |
| Anomaly rate | About 0.13 % fraudulent |
| License | Simulator: GPL-3.0 (GitHub); Kaggle data: CC BY-SA 4.0 |
| Released | 2016 (EMSS); Kaggle data set PaySim1 |
| Links | [Source](https://github.com/BBQtime/Synthetic-Financial-Datasets-For-Fraud-Detection) |

</div>
<!-- END:facts -->

!!! note "No data preview"
    The pre-generated data is hosted on Kaggle, which requires an account. The diagram shows the simulator's structure.

```mermaid
flowchart LR
  A[Real transaction logs<br/>aggregated statistics] --> B[Agent-based simulator]
  B --> C[Customers and merchants]
  B --> D[Fraudster agents]
  C --> E[CASH-IN, CASH-OUT,<br/>DEBIT, PAYMENT, TRANSFER]
  D --> E
  E --> F[Transaction log<br/>with isFraud]
```

## Origin and collection

PaySim was developed by Edgar Lopez-Rojas and colleagues at the Blekinge Institute of Technology. Real transaction data from a mobile-money service is confidential, so the authors calibrated an agent-based simulator on aggregated statistics from one month of real logs and released synthetic data instead.

## Anomalies and labels

Fraudster agents take over customer accounts, transfer the balance to another account and cash it out. `isFraud` marks these transactions; `isFlaggedFraud` marks transfers above a fixed amount, a simple rule of the simulated business. Fraud only appears in `TRANSFER` and `CASH_OUT` transactions.

## Format and access

The Kaggle data set is one CSV file. The simulator source is on GitHub and can generate new logs with different parameters.

## Known issues

- **Synthetic fraud.** Fraud follows a fixed pattern, so simple rules on balances can separate it almost perfectly.
- **Balance columns** are inconsistent for merchant accounts and some transactions; check before using them as features.
- **Not a regular time series.** It is an event log; aggregate per account or per hour for time-series methods.

## Citation

```bibtex
@inproceedings{lopezrojas2016paysim,
  title     = {{PaySim}: A Financial Mobile Money Simulator for Fraud Detection},
  author    = {Lopez-Rojas, Edgar Alonso and Elmir, Ahmad and Axelsson, Stefan},
  booktitle = {Proceedings of the 28th European Modeling and Simulation Symposium (EMSS)},
  pages     = {249--255},
  year      = {2016}
}
```
