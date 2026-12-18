-- ============================================================================
-- Customer Churn & Retention Analytics
-- Script 01: Database & Table Schema Setup
-- Database Dialect: MySQL 8.0+
-- ============================================================================

CREATE DATABASE IF NOT EXISTS customer_churn_analytics;
USE customer_churn_analytics;

CREATE TABLE IF NOT EXISTS customer_churn (
    customer_id INT PRIMARY KEY,
    churn TINYINT NOT NULL COMMENT '1 = Churned, 0 = Retained',
    tenure_months INT NULL COMMENT 'Tenure in months with company',
    preferred_login_device VARCHAR(50) NULL,
    city_tier INT NULL,
    warehouse_to_home_km FLOAT NULL,
    preferred_payment_mode VARCHAR(50) NULL,
    gender VARCHAR(20) NULL,
    hours_spent_on_app FLOAT NULL,
    devices_registered INT NULL,
    preferred_order_category VARCHAR(50) NULL,
    satisfaction_score INT NULL COMMENT '1 to 5 scale',
    marital_status VARCHAR(20) NULL,
    number_of_addresses INT NULL,
    complaint_flag TINYINT NOT NULL DEFAULT 0 COMMENT '1 = Complaint registered, 0 = No complaint',
    order_amount_hike_pct FLOAT NULL,
    coupons_used INT NULL,
    order_count INT NULL,
    days_since_last_order FLOAT NULL,
    cashback_amount DECIMAL(10, 2) NULL,
    
    -- Feature engineered fields
    tenure_missing TINYINT DEFAULT 0,
    recency_missing TINYINT DEFAULT 0,
    order_count_missing TINYINT DEFAULT 0,
    data_quality_flag TINYINT DEFAULT 0,
    tenure_bucket VARCHAR(50) NULL,
    order_frequency_segment VARCHAR(50) NULL,
    recency_segment VARCHAR(50) NULL,
    satisfaction_segment VARCHAR(50) NULL,
    high_order_frequency TINYINT NULL,
    recent_purchase TINYINT NULL,
    high_app_engagement TINYINT NULL,
    dissatisfied_complainer TINYINT NULL,
    retention_segment VARCHAR(50) NOT NULL,
    CHECK (churn IN (0, 1)),
    CHECK (complaint_flag IN (0, 1)),
    CHECK (satisfaction_score BETWEEN 1 AND 5),
    CHECK (tenure_months >= 0),
    CHECK (order_count >= 1),
    CHECK (days_since_last_order >= 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
