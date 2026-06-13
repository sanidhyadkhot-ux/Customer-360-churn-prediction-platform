# Power BI Measures

Total Customers = DISTINCTCOUNT(customer_360[customer_id])
High Risk Customers = CALCULATE([Total Customers], customer_360[churn_risk_band] = "High")
Revenue At Risk = CALCULATE(SUM(customer_360[clv_proxy]), customer_360[churn_risk_band] = "High")
