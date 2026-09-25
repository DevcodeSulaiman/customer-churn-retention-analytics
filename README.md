# Customer Churn & Retention Analytics

### Behavioural Analytics | Customer Retention | SQL | Python | MySQL | Power BI

**Author:** Md Sulaiman Qamar

An end-to-end customer churn and retention analytics project focused on identifying behavioural signals associated with churn, segmenting customers by retention risk, and translating analytical findings into practical retention actions.

---

> 🚧 **Project Status: Work in Progress**
> 
> - **Completed:** Data Cleaning, Feature Engineering, SQL Schema & Validation, SQL Analytical Queries, Behavioural Churn Analysis, Retention Segmentation Framework, Retention Opportunity Scenario Analysis, Portfolio Documentation.
> - **In Progress / Planned:** Interactive Power BI Dashboard, Baseline Churn Prediction Model (ML).

---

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

Customer acquisition costs significantly exceed retention costs. To protect customer lifetime value and optimize customer success allocation, this analysis answers the following core business questions:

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
- **Power BI** *(Planned)*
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
| **Power BI Dashboard** | 3-page interactive dashboard design & DAX measure specification | Planned |
| **Churn Prediction** | Baseline ML classification modeling (Logistic Regression / Random Forest) | Optional |

---

## Key Findings

All findings reflect observed historical associations in the dataset:

- **Tenure:** Churn is heavily front-loaded in the first 90 days. Customers in the `0–3 month` group showed an observed churn rate of **41.86%** (653 of 948 total churners), compared with **7.46%** for the `4–6 month` group, **5.68%** for `7–12 months`, and **6.48%** for `13–24 months`.
- **Complaints:** Customers with a registered complaint had an observed churn rate of **31.67%**, compared with **10.93%** among customers without a complaint (nearly 3x elevated risk).
- **Recency (Days Since Last Order):** The `0–2 day` recency group had an observed churn rate of **24.92%**, compared to **13.86%** for `3–5 days`, **11.90%** for `6–10 days`, and **6.17%** for `11+ days`.
- **Order Frequency:** Single-purchase (`18.05%` churn rate) and low-frequency (`2–3 orders`, `18.28%` churn rate) customers represent 79.5% of total historical churn. However, repeat buyers with `6+ orders` still exhibited a **15.95%** observed churn rate.
- **Product Category:** Highest observed churn occurs in `Mobile Phone` (**27.54%**) and `Mobile` (**27.19%**), compared to `Laptop & Accessory` (**10.24%**) and `Grocery` (**4.88%**).
- **Payment Mode:** Cash on Delivery (**24.90%**) and E-wallet (**22.80%**) showed higher observed churn than Credit Card (**14.21%**), Debit Card (**15.38%**), and UPI (**17.39%**).

---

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

## Project Structure

```text
customer-churn-retention-analytics/
│
├── data/
│   ├── raw/
│   │   └── E Commerce Dataset.xlsx     # Source raw dataset
│   └── cleaned/
│       └── customer_churn_cleaned.csv  # Cleaned dataset with engineered features
│
├── notebooks/
│   └── data_cleaning_and_analysis.ipynb # Primary Python analysis notebook
│
├── python/
│   └── import_to_mysql.py              # Automated MySQL batch import script
│
├── sql/
│   ├── 01_database_setup.sql           # Table DDL & schema setup
│   ├── 02_data_validation.sql          # Baseline validation & null checks
│   ├── 03_churn_analysis.sql           # Behavioral churn analysis queries
│   └── 04_retention_segmentation.sql   # Segmentation & scenario analysis queries
│
├── reports/
│   └── analysis_notes.md               # Analytical findings & operational playbook
│
├── powerbi/
│   └── README.md                       # Power BI specifications & DAX measures
│
├── README.md                           # Main project documentation
├── .gitignore                          # Git exclusion rules
└── requirements.txt                    # Python dependencies
```

---

## How to Run & Reproduce

### 1. Clone & Environment Setup
```bash
git clone https://github.com/mdsulaimanqamar/customer-churn-retention-analytics.git
cd customer-churn-retention-analytics

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Data Cleaning & Analysis Notebook
Open and run `notebooks/data_cleaning_and_analysis.ipynb` in Jupyter Notebook or VS Code to process `data/raw/E Commerce Dataset.xlsx` and generate `data/cleaned/customer_churn_cleaned.csv`.

### 3. Database Setup & MySQL Import
```bash
# Execute DDL in MySQL
mysql -u root -p < sql/01_database_setup.sql

# Ingest cleaned dataset into MySQL table
python python/import_to_mysql.py
```

### 4. Execute SQL Analytical Queries
Run `sql/02_data_validation.sql`, `sql/03_churn_analysis.sql`, and `sql/04_retention_segmentation.sql` in MySQL Workbench or CLI.
