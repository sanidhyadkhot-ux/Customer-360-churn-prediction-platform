CREATE OR REPLACE VIEW gold.churn_scoring AS SELECT customer_id, churn_probability, churn_risk_band, recommended_action FROM gold.customer_360;
