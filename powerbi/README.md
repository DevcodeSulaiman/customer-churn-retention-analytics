# Customer Churn & Retention Analytics | Power BI

Open [Churn.pbip](Churn.pbip) from a local checkout in Power BI Desktop for Windows with Power BI project and enhanced report format (PBIR) support. Keep the sibling report and semantic model directories together. The repository stores editable project files. No imported data cache or local credentials are committed.

## Refresh

1. Open the project and choose **Refresh**. The default Web source is the public cleaned CSV pinned to the audited Git revision. Select Anonymous for raw.githubusercontent.com if prompted.
2. To analyse your own regenerated snapshot, use **Transform data → Edit parameters** and set **CsvPath** to the absolute path of the cleaned CSV. Apply and refresh. Clear the parameter to restore the pinned source. Avoid committing a machine-specific path.
3. Compare the unfiltered cards with the checks below. Save a local PBIX copy if desired.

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

The [semantic model](Churn.SemanticModel/model.bim) contains the source parameter, Power Query transformations and DAX. Rates are fractions formatted as percentages. Shares use the selected population across segments. Blank denominators yield blank rates. The report definitions were schema-checked and the model deserialized with Microsoft Tabular libraries. Desktop refresh, visual layout and slicer interactions still require manual verification.
