SELECT initial_segment, COUNT(*) customers, AVG(churn_probability) avg_churn_probability, AVG(clv_proxy) avg_clv FROM gold.customer_360 GROUP BY initial_segment;
