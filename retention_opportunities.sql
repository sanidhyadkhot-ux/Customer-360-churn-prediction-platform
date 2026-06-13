SELECT churn_risk_band, recommended_action, COUNT(*) customers, SUM(clv_proxy) clv_at_risk FROM gold.customer_360 GROUP BY churn_risk_band, recommended_action;
