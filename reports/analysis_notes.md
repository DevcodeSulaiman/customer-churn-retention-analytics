# Customer Churn & Retention Analytics — Project Notes & Findings

## 1. Overall Churn Metrics
- **Total Customers Analyzed:** 5,630
- **Historical Churned Customers:** 948 (16.84% observed churn rate)
- **Historical Retained Customers:** 4,682 (83.16% observed retention rate)
- **Baseline Context:** Attrition is concentrated in specific customer lifecycle stages and operational touchpoints rather than evenly distributed across the entire customer base.

---

## 2. Tenure Analysis
- **0–3 Months (New Customers):** 1,560 customers | 653 churned | **41.86% observed churn rate**
- **4–6 Months:** 590 customers | 44 churned | **7.46% observed churn rate**
- **7–12 Months:** 1,320 customers | 75 churned | **5.68% observed churn rate**
- **13–24 Months:** 1,467 customers | 95 churned | **6.48% observed churn rate**
- **25–36 Months:** 425 customers | 0 churned | **0.00% observed churn rate**
- **37+ Months:** 4 customers | 0 churned | **0.00% observed churn rate**
- **Missing Tenure Field:** 264 customers | 81 churned | **30.68% observed churn rate**

**Key Insight:** The 0–3 month group accounts for 653 of 948 observed churners (68.88%). The snapshot cannot establish precise churn timing.

---

## 3. Complaint Analysis
- **No Complaint Registered:** 4,026 customers | 440 churned | **10.93% observed churn rate**
- **Complaint Registered:** 1,604 customers | 508 churned | **31.67% observed churn rate**

**Key Insight:** Registering a customer complaint is associated with a nearly 3x increase in observed churn rate (31.67% vs 10.93%). Complaints represent a major operational friction signal.

---

## 4. Recency Analysis (Days Since Last Order)
- **0–2 Days:** 1,902 customers | 474 churned | **24.92% observed churn rate**
- **3–5 Days:** 1,559 customers | 216 churned | **13.86% observed churn rate**
- **6–10 Days:** 1,554 customers | 185 churned | **11.90% observed churn rate**
- **11+ Days:** 308 customers | 19 churned | **6.17% observed churn rate**
- **Missing Recency Data:** 307 customers | 54 churned | **17.59% observed churn rate**

**Key Insight:** High recency of order activity does not inversely correlate with churn in this snapshot; customers with 0–2 days recency show the highest observed churn (24.92%). Investigate tenure and complaint mix before attributing this to post-purchase issues.

---

## 5. Order Frequency Analysis
- **1 Order:** 1,751 customers | 316 churned | **18.05% observed churn rate**
- **2–3 Orders:** 2,396 customers | 438 churned | **18.28% observed churn rate**
- **4–5 Orders:** 385 customers | 42 churned | **10.91% observed churn rate**
- **6+ Orders (High Frequency):** 840 customers | 134 churned | **15.95% observed churn rate**

- **Missing order count:** 258 customers | 18 churned | 6.98% observed churn rate

**Key Insight:** Customers with one to three orders in the last month constitute the majority of churners (754 of 948, or 79.5%). However, repeat buyers with 6+ orders still experience notable attrition (15.95%), indicating that order volume alone does not fully protect against churn.

---

## 6. Preferred Order Category Analysis
- **Mobile Phone:** 1,271 customers | 350 churned | **27.54% observed churn rate**
- **Mobile:** 809 customers | 220 churned | **27.19% observed churn rate**
- **Fashion:** 826 customers | 128 churned | **15.50% observed churn rate**
- **Laptop & Accessory:** 2,050 customers | 210 churned | **10.24% observed churn rate**
- **Others:** 264 customers | 20 churned | **7.58% observed churn rate**
- **Grocery:** 410 customers | 20 churned | **4.88% observed churn rate**

**Key Insight:** Electronics and mobile categories (Mobile / Mobile Phone) exhibit the highest observed churn (>27%), whereas consumable categories like Grocery display low churn (4.88%).

---

## 7. Preferred Payment Mode Analysis
- **Cash on Delivery (COD):** 514 customers | 128 churned | **24.90% observed churn rate**
- **E-wallet:** 614 customers | 140 churned | **22.80% observed churn rate**
- **UPI:** 414 customers | 72 churned | **17.39% observed churn rate**
- **Debit Card:** 2,314 customers | 356 churned | **15.38% observed churn rate**
- **Credit Card:** 1,774 customers | 252 churned | **14.21% observed churn rate**

**Key Insight:** Cash on Delivery and E-wallet users have substantially higher observed churn rates (>22%) compared to Credit/Debit card users (14%–15%). Customer mix may contribute to these differences.

---

## 8. Retention Segmentation Framework
To target retention efforts efficiently, customers are assigned to three priority segments and one residual group based on tenure and complaint status:

| Segment | Criteria | Customer Count | % of Customer Base | Historical Churners | Observed Churn Rate | % of Total Churn |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. New + Complaint** | Tenure 0–3M, Complaint = 1 | 522 | 9.27% | 345 | **66.09%** | 36.39% |
| **2. New + No Complaint** | Tenure 0–3M, Complaint = 0 | 1,038 | 18.44% | 308 | **29.67%** | 32.49% |
| **3. Established + Complaint**| Tenure >= 4M, Complaint = 1 | 1,011 | 17.96% | 116 | **11.47%** | 12.24% |
| **4. Other** | All remaining customers | 3,059 | 54.33% | 179 | **5.85%** | 18.88% |

### Priority Segments Combined Impact (Segments 1 + 2 + 3)
- **Total Priority Base:** 2,571 customers (**45.67%** of overall customer base)
- **Concentration of Churn:** 769 historical churners (**81.12%** of all historical churn)
- *Takeaway:* These rules cover 81.12% of churn labels in 45.67% of records. Actual campaign reach and lift are unknown.

---

### Missing-tenure review

Other contains 2,795 established customers without complaints (98 churners), 193 unknown-tenure customers without complaints (34 churners) and 71 unknown-tenure customers with complaints (47 churners). Reviewing the latter group alongside the original priority list increases historical coverage to 816/948 (86.08%). The corresponding 10% and 20% scenarios are 82 and 163. Verify tenure before assigning a lifecycle intervention.

## 9. Secondary Risk Overlay: High-Frequency + Complaint
- **Criteria:** `order_count >= 6` AND `complaint_flag = 1`
- **Customer Base:** 223 customers
- **Historical Churners:** 74 churned (**33.18% observed churn rate**)
- *Strategic Note:* This group is **NOT** a fourth mutually exclusive primary segment (62 belong to Segment 1, 157 to Segment 3 and four to Other, including two churners). Instead, it serves as a review queue based on recent volume and complaints. The median-based high_order_frequency feature uses two orders in this snapshot. Only the explicit six-order rule defines this overlay.

---

## 10. Retention Opportunity Scenario Sizing
Evaluating hypothetical relative churn reductions across the priority segment churn base (769 historical churners):

- **Scenario A (10% Relative Churn Reduction):**
  - ~77 customers retained (`769 * 0.10 = 76.9`)
- **Scenario B (20% Relative Churn Reduction):**
  - ~154 customers retained (`769 * 0.20 = 153.8`)

*Note:* These calculations are sensitivity checks on customer volume and do NOT represent financial forecasts or guaranteed campaign results.

---

## 11. Data Limitations & Analytical Boundaries
1. **Absence of Monetary Revenue Data:** The dataset does not provide a transaction revenue or order-value column (`cashback_amount` reflects promotional payouts, not order revenue; `order_count` reflects transaction frequency). Consequently, monetary "at-risk revenue" is explicitly not computed.
2. **Lack of Transaction Timestamps:** The dataset contains static tenure and recency attributes without timestamped order logs, preventing the construction of true time-based cohort retention heatmaps.
3. **Observational Association vs Causality:** All reported relationships (e.g., tenure buckets, complaint flags) reflect observed historical patterns in static data. They should be interpreted as risk markers rather than proven causal mechanisms.

---

4. **Record dependencies:** All 2,815 pairs separated by 2,815 IDs share the same churn label. Their cashback differs by 25. See the [grouped evaluation and sensitivity analysis](../README.md#source-quality-and-classification). The source does not explain this structure.
5. **Observation window:** Order counts and complaints cover the last month. Lifetime order history, issue resolution and intervention effects are unknown.

## 12. Operational Retention Playbook (Proposed Business Actions)

These business recommendations represent proposed operational strategies based on observed risk patterns:

### Priority Segment 1: New + Complaint (Extreme Risk — 66.09% Observed Churn)
- **Immediate Service Recovery:** Trigger priority ticketing and SLA response (<4 hours) for complaints raised within the first 90 days.
- **Root-Cause Resolution & Follow-Up:** Mandate direct customer outreach after complaint resolution to confirm satisfaction.
- **Targeted Recovery Gesture:** Provide a goodwill coupon or shipping credit on the next order to rebuild trust following a verified service issue.

### Priority Segment 2: New + No Complaint (High Onboarding Risk — 29.67% Observed Churn)
- **First-90-Day Activation Journeys:** Implement automated onboarding email/SMS sequences highlighting top product categories and platform benefits.
- **Second Purchase Incentive:** Deliver a targeted follow-up recommendation within 14 days of the initial order to encourage repeat purchase.
- **Proactive Engagement:** Prompt new users for feedback post-delivery to detect silent dissatisfaction before churn occurs.

### Priority Segment 3: Established + Complaint (Loyalty Attrition Risk — 11.47% Observed Churn)
- **Dedicated Account Servicing:** Route complaints from customers with tenure >= 4 months to senior customer support representatives.
- **Proactive Re-engagement:** Send personalized re-engagement check-ins following issue resolution.
- **Activity Monitoring:** Track post-complaint ordering frequency to detect drop-offs early and intervene before complete account abandonment.
