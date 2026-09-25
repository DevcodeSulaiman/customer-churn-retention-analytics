# Power BI Dashboard Preparation & Specification

> **Project Status Notice:** The Power BI interactive dashboard is currently **WORK IN PROGRESS (Pending Build)**. This document specifies the data model, metric calculations, and page layout architecture designed for upcoming implementation in Power BI Desktop.

---

## Data Source & Connection

- **Primary Source File:** `data/cleaned/customer_churn_cleaned.csv`  
  *(Alternative connection: MySQL table `customer_churn_analytics.customer_churn`)*
- **Data Refresh Mode:** Import mode
- **Primary Granularity:** Single row per `customer_id` (5,630 total rows)

---

## Planned DAX Measures

```dax
// 1. Total Customer Count
Total Customers = COUNT(customer_churn[customer_id])

// 2. Churned Customer Count
Churned Customers = CALCULATE(COUNT(customer_churn[customer_id]), customer_churn[churn] == 1)

// 3. Retained Customer Count
Retained Customers = CALCULATE(COUNT(customer_churn[customer_id]), customer_churn[churn] == 0)

// 4. Overall Churn Rate %
Churn Rate % = DIVIDE([Churned Customers], [Total Customers], 0) * 100

// 5. Overall Retention Rate %
Retention Rate % = 100 - [Churn Rate %]

// 6. Priority Segment Customer Count (Segments 1, 2 & 3)
Priority Risk Customers = 
CALCULATE(
    COUNT(customer_churn[customer_id]),
    customer_churn[retention_segment] IN { "1. New + Complaint", "2. New + No Complaint", "3. Established + Complaint" }
)

// 7. Priority Segment Churn Rate %
Priority Churn Rate % = 
CALCULATE(
    AVERAGE(customer_churn[churn]),
    customer_churn[retention_segment] IN { "1. New + Complaint", "2. New + No Complaint", "3. Established + Complaint" }
) * 100
```

---

## Dashboard Structure & Page Layout Specification

### Page 1: Executive Churn Overview
- **Header KPI Cards:**
  - Total Customers (`5,630`)
  - Churned Customers (`948`)
  - Overall Churn Rate (`16.84%`)
  - Retention Rate (`83.16%`)
  - Priority Risk Customers (`2,571`)
- **Visualizations:**
  - **Bar Chart:** Observed Churn Rate by Tenure Bucket (`0–3 Months` vs `4–6 Months` vs `7–12 Months` vs `13–24 Months` vs `25–36 Months` vs `37+ Months`)
  - **Donut Chart:** Customer Distribution by Complaint Status (`Complaint` vs `No Complaint`)
  - **Bar Chart:** Mutually Exclusive Retention Segments Summary (Customer Count & Observed Churn Rate)
  - **Slicers:** City Tier, Gender, Preferred Login Device

### Page 2: Customer Risk & Behavioral Drivers
- **Visualizations:**
  - **Column Chart:** Observed Churn Rate by Satisfaction Score (`1` to `5`)
  - **Bar Chart:** Observed Churn Rate by Recency Segment (`0–2 Days`, `3–5 Days`, `6–10 Days`, `11+ Days`)
  - **Bar Chart:** Observed Churn Rate by Order Frequency Segment (`1 Order`, `2–3 Orders`, `4–5 Orders`, `6+ Orders`)
  - **Bar Chart:** Observed Churn Rate by Preferred Order Category (`Mobile Phone`, `Mobile`, `Fashion`, `Laptop & Accessory`, `Others`, `Grocery`)
  - **Bar Chart:** Observed Churn Rate by Preferred Payment Mode (`Cash on Delivery`, `E-wallet`, `UPI`, `Debit Card`, `Credit Card`)

### Page 3: Retention Strategy & Opportunity Sizing
- **Visualizations:**
  - **Summary Table:** Priority Retention Segments Breakdown (Customer Base, % of Total Base, Historical Churners, Observed Churn Rate, % of Total Churn)
  - **Scenario Slicers / Cards:** Hypothetical Relative Churn Reductions (10% Reduction = ~77 Customers Retained; 20% Reduction = ~154 Customers Retained)
  - **Highlight Card / Callout:** Secondary Risk Overlay — High-Frequency (6+ Orders) with Complaint (223 customers, 33.18% observed churn rate)
  - **Text Panel:** Operational Playbook & Strategic Business Recommendations (Segment-specific actions)
