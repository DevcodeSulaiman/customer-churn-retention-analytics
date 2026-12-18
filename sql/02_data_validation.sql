-- ============================================================================
-- Customer Churn & Retention Analytics
-- Script 02: Data Validation & Initial Sanity Checks
-- Database Dialect: MySQL 8.0+
-- ============================================================================

USE customer_churn_analytics;

-- 1. Total Customer Count Verification (Expected: 5,630)
SELECT 
    COUNT(*) AS total_customers
FROM customer_churn;

-- 2. Overall Churn & Retention Baseline (Expected: 948 churned, 4,682 retained, 16.84% churn rate)
SELECT 
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    COUNT(*) - SUM(churn) AS retained_customers,
    ROUND(AVG(churn) * 100, 2) AS churn_rate_pct,
    ROUND((1 - AVG(churn)) * 100, 2) AS retention_rate_pct
FROM customer_churn;

-- 3. Null / Missing Value Audit across Key Behavioral Fields
SELECT 
    COUNT(*) - COUNT(tenure_months) AS missing_tenure_count,
    ROUND((COUNT(*) - COUNT(tenure_months)) * 100.0 / COUNT(*), 2) AS missing_tenure_pct,
    COUNT(*) - COUNT(days_since_last_order) AS missing_recency_count,
    ROUND((COUNT(*) - COUNT(days_since_last_order)) * 100.0 / COUNT(*), 2) AS missing_recency_pct,
    COUNT(*) - COUNT(order_count) AS missing_order_count,
    ROUND((COUNT(*) - COUNT(order_count)) * 100.0 / COUNT(*), 2) AS missing_order_count_pct,
    COUNT(*) - COUNT(hours_spent_on_app) AS missing_app_hours_count,
    COUNT(*) - COUNT(warehouse_to_home_km) AS missing_distance_count,
    COUNT(*) - COUNT(coupons_used) AS missing_coupons,
    COUNT(*) - COUNT(order_amount_hike_pct) AS missing_hike
FROM customer_churn;

-- 4. Data Quality Anomaly Flag Distribution
SELECT 
    data_quality_flag,
    COUNT(*) AS customer_count,
    SUM(churn) AS churned_customers,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct
FROM customer_churn
GROUP BY data_quality_flag;

-- These exception counts should all be zero.
SELECT COUNT(*) - COUNT(DISTINCT customer_id) AS duplicate_ids,
       SUM(churn NOT IN (0,1) OR complaint_flag NOT IN (0,1)) AS invalid_flags,
       SUM(NOT (tenure_missing <=> (tenure_months IS NULL))
        OR NOT (recency_missing <=> (days_since_last_order IS NULL))
        OR NOT (order_count_missing <=> (order_count IS NULL))) AS inconsistent_missing,
       SUM(NOT (retention_segment <=> CASE
           WHEN tenure_months <= 3 AND complaint_flag = 1 THEN '1. New + Complaint'
           WHEN tenure_months <= 3 THEN '2. New + No Complaint'
           WHEN tenure_months >= 4 AND complaint_flag = 1 THEN '3. Established + Complaint'
           ELSE '4. Other' END)) AS inconsistent_segment
FROM customer_churn;
