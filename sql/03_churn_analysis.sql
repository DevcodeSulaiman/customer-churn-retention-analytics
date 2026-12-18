-- ============================================================================
-- Customer Churn & Retention Analytics
-- Script 03: Behavioral Churn Driver Analysis
-- Database Dialect: MySQL 8.0+
-- ============================================================================

USE customer_churn_analytics;

-- 1. Complaint Status vs Churn Rate
SELECT 
    CASE complaint_flag 
        WHEN 1 THEN 'Complaint Registered'
        ELSE 'No Complaint'
    END AS complaint_status,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct
FROM customer_churn
GROUP BY complaint_flag
ORDER BY complaint_flag DESC;

-- 2. Tenure Bucket vs Churn Rate
SELECT 
    COALESCE(tenure_bucket, 'Missing Tenure') AS tenure_group,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct
FROM customer_churn
GROUP BY tenure_bucket
ORDER BY 
    CASE 
        WHEN tenure_bucket = '0-3 Months' THEN 1
        WHEN tenure_bucket = '4-6 Months' THEN 2
        WHEN tenure_bucket = '7-12 Months' THEN 3
        WHEN tenure_bucket = '13-24 Months' THEN 4
        WHEN tenure_bucket = '25-36 Months' THEN 5
        WHEN tenure_bucket = '37+ Months' THEN 6
        ELSE 7
    END;

-- 3. Recency Segment (Days Since Last Order) vs Churn Rate
SELECT 
    COALESCE(recency_segment, 'Missing Recency') AS recency_group,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct
FROM customer_churn
GROUP BY recency_segment
ORDER BY 
    CASE 
        WHEN recency_segment = '0-2 Days' THEN 1
        WHEN recency_segment = '3-5 Days' THEN 2
        WHEN recency_segment = '6-10 Days' THEN 3
        WHEN recency_segment = '11+ Days' THEN 4
        ELSE 5
    END;

-- 4. Order Frequency Segment vs Churn Rate
SELECT 
    COALESCE(order_frequency_segment, 'Missing Order Count') AS order_frequency_group,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct
FROM customer_churn
GROUP BY order_frequency_segment
ORDER BY 
    CASE 
        WHEN order_frequency_segment = '1 Order' THEN 1
        WHEN order_frequency_segment = '2-3 Orders' THEN 2
        WHEN order_frequency_segment = '4-5 Orders' THEN 3
        WHEN order_frequency_segment = '6+ Orders' THEN 4
        ELSE 5
    END;

-- 5. Satisfaction Score vs Churn Rate
SELECT 
    satisfaction_score,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct
FROM customer_churn
GROUP BY satisfaction_score
ORDER BY satisfaction_score ASC;

-- 6. Preferred Order Category vs Churn Rate
SELECT 
    preferred_order_category,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct
FROM customer_churn
GROUP BY preferred_order_category
ORDER BY observed_churn_rate_pct DESC;

-- 7. Preferred Payment Mode vs Churn Rate
SELECT 
    preferred_payment_mode,
    COUNT(*) AS total_customers,
    SUM(churn) AS churned_customers,
    ROUND(AVG(churn) * 100, 2) AS observed_churn_rate_pct
FROM customer_churn
GROUP BY preferred_payment_mode
ORDER BY observed_churn_rate_pct DESC;

-- Show all six tenure and complaint groups, including unknown tenure.
SELECT CASE WHEN tenure_months IS NULL THEN 'Unknown'
            WHEN tenure_months <= 3 THEN 'New' ELSE 'Established' END AS tenure_status,
       complaint_flag, COUNT(*) AS customers, SUM(churn) AS churners,
       ROUND(100 * AVG(churn), 2) AS churn_pct
FROM customer_churn
GROUP BY tenure_status, complaint_flag
ORDER BY churn_pct DESC;
