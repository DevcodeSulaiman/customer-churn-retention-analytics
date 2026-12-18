-- ============================================================================
-- Customer Churn & Retention Analytics
-- Script 04: Retention Segmentation & Opportunity Analysis
-- Database Dialect: MySQL 8.0+
-- ============================================================================

USE customer_churn_analytics;

-- 1. Mutually Exclusive Retention Segments Summary
SELECT 
    retention_segment,
    COUNT(*) AS customer_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customer_churn), 2) AS pct_of_customer_base,
    SUM(churn) AS churned_count,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct,
    ROUND(SUM(churn) * 100.0 / NULLIF((SELECT SUM(churn) FROM customer_churn), 0), 2) AS pct_of_total_churn
FROM customer_churn
GROUP BY retention_segment
ORDER BY retention_segment ASC;

-- 2. Combined Priority Segments Impact (Segments 1, 2, and 3)
SELECT 
    COUNT(*) AS priority_customer_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customer_churn), 2) AS pct_of_total_base,
    SUM(churn) AS priority_historical_churners,
    ROUND(SUM(churn) * 100.0 / NULLIF((SELECT SUM(churn) FROM customer_churn), 0), 2) AS pct_of_total_churn
FROM customer_churn
WHERE retention_segment IN ('1. New + Complaint', '2. New + No Complaint', '3. Established + Complaint');

-- 3. Secondary Risk Overlay: High-Frequency (6+ Orders) with Complaint
SELECT 
    'High-Frequency + Complaint Overlay' AS risk_flag,
    COUNT(*) AS customer_count,
    SUM(churn) AS churned_customers,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct
FROM customer_churn
WHERE order_count >= 6 AND complaint_flag = 1;

-- Compare historical coverage and hypothetical relative reductions.
WITH populations AS (
    SELECT 'Original' AS strategy, churn FROM customer_churn
    WHERE retention_segment <> '4. Other'
    UNION ALL
    SELECT 'Include unknown tenure with complaints', churn FROM customer_churn
    WHERE retention_segment <> '4. Other' OR complaint_flag = 1
)
SELECT strategy, COUNT(*) AS customers, SUM(churn) AS churners,
       ROUND(100 * SUM(churn) / NULLIF((SELECT SUM(churn) FROM customer_churn), 0), 2) AS coverage_pct,
       ROUND(SUM(churn) * 0.10) AS scenario_10pct,
       ROUND(SUM(churn) * 0.20) AS scenario_20pct
FROM populations GROUP BY strategy ORDER BY customers;
