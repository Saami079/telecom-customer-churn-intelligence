DROP VIEW IF EXISTS vw_executive_retention_command;
DROP VIEW IF EXISTS vw_churn_risk_intelligence;
DROP VIEW IF EXISTS vw_retention_action_board;

-- =====================================================
-- VIEW 1: Executive Retention Command Center
-- =====================================================

CREATE VIEW vw_executive_retention_command AS
SELECT
    customer_id,
    churn,
    contract,
    internet_service,
    payment_method,
    tenure_risk_band,
    customer_value_tier,
    monthly_charges,
    total_charges,
    revenue_at_risk,
    churn_pressure_score,
    customer_stability_score,
    service_stickiness_score,
    retention_priority_index,
    contract_volatility_score,
    high_risk_high_value_segment,

    CASE 
        WHEN churn = 'Yes' THEN 1 ELSE 0 
    END AS churn_flag,

    CASE
        WHEN customer_stability_score >= 120 THEN 'Stable & Defensible'
        WHEN customer_stability_score >= 80 THEN 'Moderately Stable'
        WHEN customer_stability_score >= 40 THEN 'Fragile'
        ELSE 'Critical Instability'
    END AS stability_segment,

    CASE
        WHEN revenue_at_risk >= 1500 THEN 'Severe Revenue Exposure'
        WHEN revenue_at_risk >= 900 THEN 'High Revenue Exposure'
        WHEN revenue_at_risk >= 400 THEN 'Moderate Revenue Exposure'
        ELSE 'Low Revenue Exposure'
    END AS revenue_risk_segment

FROM telco_customer_churn;


-- =====================================================
-- VIEW 2: Churn Risk Intelligence System
-- =====================================================

CREATE VIEW vw_churn_risk_intelligence AS
SELECT
    customer_id,
    churn,
    gender,
    senior_citizen,
    partner,
    dependents,
    tenure,
    tenure_risk_band,
    contract,
    payment_method,
    internet_service,
    online_security,
    online_backup,
    device_protection,
    tech_support,
    streaming_tv,
    streaming_movies,
    monthly_charges,
    revenue_at_risk,
    churn_pressure_score,
    service_dependency_score,
    service_stickiness_score,
    customer_stability_score,
    contract_volatility_score,

    CASE 
        WHEN churn = 'Yes' THEN 1 ELSE 0 
    END AS churn_flag,

    CASE
        WHEN service_dependency_score >= 7 THEN 'Deep Bundle Dependency'
        WHEN service_dependency_score >= 5 THEN 'Moderate Bundle Dependency'
        WHEN service_dependency_score >= 3 THEN 'Light Bundle Dependency'
        ELSE 'Low Service Attachment'
    END AS service_dependency_band,

    CASE
        WHEN churn_pressure_score >= 70 THEN 'Extreme Pressure'
        WHEN churn_pressure_score >= 50 THEN 'High Pressure'
        WHEN churn_pressure_score >= 30 THEN 'Moderate Pressure'
        ELSE 'Low Pressure'
    END AS churn_pressure_band,

    CASE
        WHEN contract = 'Month-to-month' 
             AND tenure_risk_band IN ('Critical Early', 'High Risk')
        THEN 'Early-Life Volatile'

        WHEN contract = 'Month-to-month' 
             AND monthly_charges >= 80
        THEN 'Expensive Flexible Customer'

        WHEN contract IN ('One year', 'Two year') 
             AND service_dependency_score >= 6
        THEN 'Contracted Service-Locked'

        ELSE 'Standard Risk Pattern'
    END AS risk_pattern

FROM telco_customer_churn;


-- =====================================================
-- VIEW 3: Retention Action Board
-- =====================================================

CREATE VIEW vw_retention_action_board AS
SELECT
    customer_id,
    churn,
    tenure,
    tenure_risk_band,
    contract,
    payment_method,
    internet_service,
    monthly_charges,
    total_charges,
    revenue_at_risk,
    churn_pressure_score,
    customer_stability_score,
    service_dependency_score,
    service_stickiness_score,
    retention_priority_index,
    customer_value_tier,
    high_risk_high_value_segment,

    CASE 
        WHEN churn = 'Yes' THEN 1 ELSE 0 
    END AS churn_flag,

    CASE
        WHEN retention_priority_index >= 900 
             AND churn = 'No'
        THEN 'Save First'

        WHEN high_risk_high_value_segment = TRUE 
             AND churn = 'No'
        THEN 'Executive Watchlist'

        WHEN customer_stability_score >= 100 
             AND monthly_charges >= 70
        THEN 'Protect & Grow'

        WHEN service_dependency_score <= 3 
             AND churn = 'No'
        THEN 'Upsell for Stickiness'

        WHEN churn = 'Yes'
        THEN 'Lost Customer Analysis'

        ELSE 'Monitor'
    END AS retention_action_segment,

    CASE
        WHEN churn = 'No'
        THEN ROUND(revenue_at_risk * 0.35, 2)
        ELSE 0
    END AS estimated_recoverable_revenue,

    CASE
        WHEN online_security = 'No'
          OR online_backup = 'No'
          OR tech_support = 'No'
          OR device_protection = 'No'
        THEN 'Service Gap Exists'
        ELSE 'No Major Service Gap'
    END AS service_gap_status

FROM telco_customer_churn;