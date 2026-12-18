# Customer Churn & Retention Analytics

### Behavioural Analytics | Customer Retention | SQL | Python | MySQL | Power BI

**Author:** Md Sulaiman Qamar

An end-to-end customer churn and retention analytics project focused on identifying behavioural signals associated with churn, segmenting customers by retention risk, and translating analytical findings into practical retention actions.

---

[Notebook](notebooks/data_cleaning_and_analysis.ipynb) · [SQL](sql) · [Power BI project](powerbi) · [Classification benchmark](python/benchmark.py) · [Findings](reports/analysis_notes.md)

The bundled workbook is a static e-commerce snapshot. This project measures historical patterns and tests classification on related records. It cannot establish when customers will leave or how many an intervention will save.

## Project Snapshot

| Metric | Value |
| :--- | ---: |
| **Customers Analysed** | 5,630 |
| **Churned Customers** | 948 |
| **Retained Customers** | 4,682 |
| **Overall Churn Rate** | 16.84% |
| **Overall Retention Rate** | 83.16% |
| **Priority Retention Segments** | 3 |
| **Customers in Priority Segments** | 2,571 |
| **Historical Churn Covered** | 81.12% |

---

## Business Problem

> *"The company is losing customers. Who is likely to churn, what behaviour signals it early, and what retention action should the business take first?"*

The following questions guide the analysis. Early warning and intervention effectiveness require additional longitudinal data.

1. **What is the overall churn rate?**
2. **How does customer tenure relate to churn?**
3. **Are customer complaints associated with higher churn rates?**
4. **How does purchase frequency relate to retention?**
5. **Does order recency provide an early behavioural indicator?**
6. **How does self-reported satisfaction correlate with churn?**
7. **Which customer segments represent the largest retention opportunity?**

---

## Tech Stack

- **Python** (Pandas, NumPy)
- **Jupyter Notebook**
- **MySQL 8.0+**
- **SQL**
- **Power BI Desktop** (PBIP / PBIR)
- **Matplotlib and scikit-learn**
- **Git / GitHub**

---

## Project Workflow

| Stage | Description | Status |
| :--- | :--- | :---: |
| **Data Understanding** | Initial inspection of raw e-commerce dataset (5,630 rows, 20 features) | Completed |
| **Data Cleaning** | Standardized schema (`snake_case`), mapped categories, handled missing values | Completed |
| **Feature Engineering** | Constructed tenure, frequency, recency, and satisfaction buckets + risk flags | Completed |
| **SQL Setup & Import** | MySQL table DDL setup and automated Python batch ingestion script | Completed |
| **Behavioural Analysis** | SQL & Python investigation of churn drivers (tenure, complaints, payment, category) | Completed |
| **Retention Segmentation** | 4 mutually exclusive retention segments + secondary risk overlay | Completed |
| **Power BI Dashboard** | Three report pages and an import model with 15 DAX measures | Verified in Power BI Desktop |
| **Retrospective classification** | Prior, logistic regression and random forest with grouped evaluation | Evaluated |

---

## Key Findings

All findings reflect observed historical associations in the dataset:

- **Tenure:** Customers in the `0–3 month` group showed an observed churn rate of **41.86%** (653 of 948 total churners), compared with **7.46%** for the `4–6 month` group, **5.68%** for `7–12 months`, and **6.48%** for `13–24 months`.
- **Complaints:** Customers with a registered complaint had an observed churn rate of **31.67%**, compared with **10.93%** among customers without a complaint (nearly 3x elevated risk).
- **Recency (Days Since Last Order):** The `0–2 day` recency group had an observed churn rate of **24.92%**, compared to **13.86%** for `3–5 days`, **11.90%** for `6–10 days`, and **6.17%** for `11+ days`.
- **Order Frequency:** Customers with one order last month (`18.05%` churn rate) and low-frequency (`2–3 orders`, `18.28%` churn rate) customers represent 79.5% of total historical churn. Customers with `6+ orders` still exhibited a **15.95%** observed churn rate.
- **Product Category:** Highest observed churn occurs in `Mobile Phone` (**27.54%**) and `Mobile` (**27.19%**), compared to `Laptop & Accessory` (**10.24%**) and `Grocery` (**4.88%**).
- **Payment Mode:** Cash on Delivery (**24.90%**) and E-wallet (**22.80%**) showed higher observed churn than Credit Card (**14.21%**), Debit Card (**15.38%**), and UPI (**17.39%**).

---

![Churn rates by tenure, recency, monthly orders and original segment](reports/churn.png)

## Retention Segmentation Framework

Customers are categorized into three primary mutually exclusive priority segments and one residual segment based on tenure and complaint history:

| Segment | Customers | Observed Churn | Customer Share | Suggested Action |
| :--- | :---:| :---:| :---:| :--- |
| **New + Complaint** | 522 | **66.09%** | 9.27% | Service recovery and complaint follow-up |
| **New + No Complaint** | 1,038 | **29.67%** | 18.44% | First-90-day activation & second-purchase engagement |
| **Established + Complaint** | 1,011 | **11.47%** | 17.96% | Service recovery and targeted re-engagement |
| **Other** | 3,059 | **5.85%** | 54.33% | Standard platform engagement and monitoring |

---

## Priority Segment Concentration

> 💡 **Key Strategic Insight:**
> 
> The three priority retention segments contain **2,571 customers** (representing **45.67%** of the total customer base) and account for **81.12% of all historical churners** (769 of 948 churned customers).
> 
> *Note: This concentration is based on historical observed churn in the dataset, not a predictive machine learning model.*

---

### Missing-tenure sensitivity

The original four groups remain reproducible. Inside Other, 47 of 71 customers with complaints and missing tenure churned (66.20%). Including those customers in a separate review queue would cover 816 of 948 historical churners (86.08%) across 2,642 customers. This is a retrospective comparison. The original KPIs below exclude that additional queue.

## Secondary Risk Overlay

- **High-Frequency + Complaint:** Customers with `6+ orders` AND `complaint_flag = 1`.
- **Customer Volume:** 223 customers | 74 historical churners (**33.18% observed churn rate**).
- **Strategic Purpose:** Evaluated as a secondary risk overlay flag to prioritize immediate resolution for high-volume accounts, rather than a fourth mutually exclusive primary segment.

---

## Retention Opportunity (Scenario Estimates)

Evaluating hypothetical relative reductions in historical churn across the priority segment churn base (**769 historical churners**):

- **Hypothetical 10% Relative Reduction:** ~77 potentially retained customers (`769 * 0.10 = 76.9`)
- **Hypothetical 20% Relative Reduction:** ~154 potentially retained customers (`769 * 0.20 = 153.8`)

> ⚠️ **Important Clarification:**
> These calculations are **SCENARIO ESTIMATES** evaluating customer volume sensitivity. They are **NOT** forecasts or financial predictions. A 10% or 20% reduction refers to a *relative reduction in historical churn volume*, not a 10 or 20 percentage-point drop in churn rate.

---

## Retention Playbook

Proposed operational strategies based on observed risk patterns:

| Segment | Retention Action |
| :--- | :--- |
| **New + Complaint** | Priority service recovery (<4h SLA), root-cause complaint resolution, post-resolution goodwill offer |
| **New + No Complaint** | First-90-day onboarding engagement, personalized recommendations within 14 days of first order |
| **Established + Complaint** | Dedicated account support, post-complaint check-ins, proactive monitoring of post-issue activity |

*Note: These represent practical business recommendations derived from analytical findings, not experimentally proven causal interventions.*

---

## Data Limitations

### 1. No Reliable Revenue Field
The dataset does not contain a reliable transaction revenue or order-value field (`cashback_amount` reflects promotional incentives, not sales revenue). Consequently, the project does **NOT** calculate ₹ at-risk revenue. Instead, customer-based retention opportunity scenarios are used.

### 2. No True Time-Based Cohort Data
The dataset lacks transaction/acquisition timestamp logs required for genuine time-based cohort retention heatmaps. Tenure-based analysis is utilized instead.

### 3. Observational Data
All identified relationships reflect observed historical associations and risk patterns in static data rather than proven causal mechanisms.

---

## Source quality and classification

The original [workbook](data/raw/E%20Commerce%20Dataset.xlsx) includes an E Comm sheet and a Data Dict sheet. Order count and complaints refer to the last month. The source does not establish the churn horizon, measurement date or whether features preceded churn. External provenance and redistribution terms are undocumented. The original datasets and author attribution are preserved.

Sorted by customer ID, all 2,815 pairs separated by 2,815 IDs share a churn label and differ by exactly 25 in cashback. Original priority coverage is 346/474 (73.00%) in the first half and 423/474 (89.24%) in the second. These are dependent observations. The script verifies the ID and cashback pattern before evaluating this snapshot.

The benchmark uses 18 original predictors, excluding ID, churn and engineered fields. It groups paired records and identical predictor profiles together. Five stratified group folds use seed 42. Imputation, scaling and one-hot encoding are fitted within each training fold. Results are arithmetic means across test folds. Precision and recall use a probability threshold of 0.50.

| Model | ROC AUC | Average precision | Precision | Recall |
|---|---:|---:|---:|---:|
| Class prior | 0.5000 | 0.1684 | 0.0000 | 0.0000 |
| Logistic regression | 0.8923 | 0.7085 | 0.7466 | 0.5148 |
| Random forest | 0.9542 | 0.8495 | 0.8950 | 0.5538 |

The forest identifies about 55% of labelled churners at this threshold. The prior predicts no positives, so its precision is reported as zero. Unknown feature timing and systematic record transformations limit generalisation. Validate prospectively on an independent, dated population before using scores for outreach.

## Run from a fresh checkout

Tested with Python 3.14, MySQL 8.0.46 and the direct versions in [requirements.txt](requirements.txt). Use MySQL 8.0.16+ for enforced checks. The notebook, benchmark and Power BI report can run independently of MySQL.

```bash
git clone --branch feature/complete-retention-analysis https://github.com/DevcodeSulaiman/customer-churn-retention-analytics.git
cd customer-churn-retention-analytics
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS or Linux instead
# source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python python/benchmark.py
python -m jupyter lab notebooks/data_cleaning_and_analysis.ipynb
```

Run all cells with the project environment to regenerate the 33-column CSV from the original Excel file. The notebook overwrites the cleaned CSV. Tests use a temporary export and compare it with the committed snapshot. Run from the repository root. The shared [validation module](python/validation.py) checks schema, IDs, flag domains, missingness and segment consistency.

### MySQL

Use a dedicated analytics schema. From the repository root open the MySQL client with an account permitted to create the database and table. In the client run:

```sql
SOURCE sql/01_database_setup.sql
```

From a shell run the importer with your MySQL username. It prompts for the password or reads CHURN_DB_PASSWORD. Use --host and --port for a different server. The SQL files target customer_churn_analytics. The importer needs SELECT, INSERT and DELETE on its InnoDB table.

```bash
python python/import_to_mysql.py --user YOUR_MYSQL_USER
```

**Each successful import replaces the entire customer_churn snapshot.** It validates before deletion and commits once after reconciliation. Failed batches roll back the transaction. Setup preserves an existing table and does not retrofit constraints. Use a fresh schema to apply new constraints.

Back in the MySQL client run:

```sql
SOURCE sql/02_data_validation.sql
SOURCE sql/03_churn_analysis.sql
SOURCE sql/04_retention_segmentation.sql
```

Expect zero exceptions in the final validation result. The last query compares the original targeting rule with the missing-tenure review option.

### Power BI

[Download the Power BI dashboard](powerbi/Churn.pbix) and open it in Power BI Desktop for Windows. The PBIX includes the original cleaned snapshot and can refresh offline. For an editable project that refreshes from the pinned GitHub CSV, open [Churn.pbip](powerbi/Churn.pbip). Either version can read a regenerated CSV through the CsvPath parameter.

![Executive overview with 5,630 customers, 16.84% churn and 83.16% retention](powerbi/screenshots/overview.png)

[Behavioural drivers](powerbi/screenshots/drivers.png) · [Retention scenarios](powerbi/screenshots/retention.png) · [Setup and verification](powerbi/README.md)

Desktop verification covered all three pages, the saved PBIX after reopening, offline and web refreshes, a local CSV refresh and a gender slicer check. The scenarios estimate customer counts under hypothetical reductions in historical churn.
