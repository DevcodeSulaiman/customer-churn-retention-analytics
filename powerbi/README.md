# Customer Churn & Retention Analytics | Power BI

## Choose a version

| File | Best for | Default refresh source |
|---|---|---|
| [Churn.pbix](Churn.pbix) | Viewing the dashboard offline in Power BI Desktop for Windows | Embedded copy of the committed cleaned CSV |
| [Churn.pbip](Churn.pbip) | Editing the project from a local checkout | Public [CSV pinned to the audited revision](https://raw.githubusercontent.com/DevcodeSulaiman/customer-churn-retention-analytics/99f7fc2e4c49fca7c3edb5541d069209551c3386/data/cleaned/customer_churn_cleaned.csv) |

The exported PBIX contains imported data and a compressed snapshot of the same CSV in Power Query. The PBIP uses a web source so changes to report definitions remain easy to review. The two files share the same visuals, measures and transformations. Keep the report and semantic model folders alongside the PBIP. Use a Desktop version with PBIP and enhanced report format (PBIR) support.

## Refresh

1. Open the PBIX to see the saved results immediately. Refresh with an empty **CsvPath** to reload its embedded snapshot.
2. For the PBIP, select **Refresh** after opening. If prompted, choose **Anonymous**, select the most specific CSV URL in the scope dropdown and click **Connect**.
3. To use regenerated data in either version, go to **Transform data → Edit parameters**. Set **CsvPath** to the absolute path of the 33-column cleaned CSV, apply and refresh. Clear the parameter to restore the default source for that file. Keep local paths and credentials out of commits.

## Pages

- **Executive overview** shows customers, churn, retention, priority volume, tenure, complaints and segment shares.
- **Behavioural drivers** compares six dimensions. Unknown buckets preserve incomplete records.
- **Retention scenarios** shows historical coverage, two hypothetical relative reductions, the six-order complaint overlay, missing-tenure complaints and suggested actions.

Use city tier, gender and login device to filter each page. Select a bar or table row to explore a subgroup. Clear selections before reconciling totals. The scenarios use the original three priority segments. Counts are rounded after applying each reduction to filtered historical churners.

## Reconciliation

| Check | Expected |
|---|---:|
| Customers / churned | 5,630 / 948 |
| Churn / retention | 16.84% / 83.16% |
| Priority customers / churners | 2,571 / 769 |
| Priority coverage | 81.12% |
| 10% / 20% scenario | 77 / 154 |
| Six or more orders with complaint | 223 |
| Overlay churn rate | 33.18% |
| Unknown tenure with complaint | 71 |

The [semantic model](Churn.SemanticModel/model.bim) contains the source parameter, Power Query transformations and DAX. Rates are fractions formatted as percentages. Shares use the selected population across segments. Blank denominators yield blank rates.

## Desktop verification

Power BI Desktop 2.157.1354.0 opened the project and refreshed the pinned web source and local CSV separately. The exported PBIX reopened with saved data and refreshed from the embedded snapshot. Selecting **Female** on Executive overview produced 2,246 customers, 348 churners and 15.49% churn. Clearing the selection restored the totals above.

The bar charts order tenure and recency by their numeric bucket order with unknowns last. The customer distribution shows exact counts. The action table shows all five groups, including both unknown-tenure groups.

## Desktop screenshots

### Executive overview

![Customer totals, tenure distribution and segment results](screenshots/overview.png)

### Behavioural drivers

![Observed churn by satisfaction, recency, monthly order frequency, product category, payment and complaint](screenshots/drivers.png)

### Retention scenarios

![Priority coverage, 10% and 20% scenarios, complaint overlay and suggested actions](screenshots/retention.png)
