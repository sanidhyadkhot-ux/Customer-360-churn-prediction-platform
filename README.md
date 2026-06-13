# Customer 360 + Churn Prediction Platform

![Project](https://img.shields.io/badge/Project-Customer%20360-blue)
![Learning Focus](https://img.shields.io/badge/Focus-Analytics%20%7C%20ML%20%7C%20BI-green)
![Stack](https://img.shields.io/badge/Stack-Python%20%7C%20SQL%20%7C%20Power%20BI%20Ready-purple)
![Status](https://img.shields.io/badge/Status-Portfolio%20Project-orange)

## Overview

This is a portfolio project I built to practise and demonstrate how customer data can be combined, cleaned, analysed and used for churn prediction.

The project brings together four common business data sources:

- CRM customer profile data
- Orders and transaction history
- Website activity data
- Support ticket data

The goal is to create a single **Customer 360 view** that helps answer important business questions:

- Which customers are most likely to churn?
- Which customers are high value?
- Which customer groups need retention campaigns?
- What behaviours indicate churn risk?
- How can marketing and CRM teams prioritise customers?

This project is designed as a learning project, but the structure follows the type of workflow used in real analytics teams.

---

## Why I Built This Project

Customer churn is a common business problem across industries such as retail, banking, SaaS, telecom, insurance and e-commerce.

I wanted to build a project that shows more than only a machine learning model. This project includes:

- Data preparation
- Feature engineering
- Customer 360 modelling
- Churn scoring
- Customer lifetime value proxy
- Retention recommendations
- Dashboard-ready outputs
- SQL and Power BI planning

This helps me show both technical skills and business understanding.

---

## Business Problem

Many companies store customer data in separate systems. CRM teams may have profile data, sales teams may have order data, digital teams may have website behaviour, and support teams may have complaints or service tickets.

When these systems are disconnected, it becomes difficult to understand the full customer journey.

This project solves that problem by creating one customer-level dataset that combines profile, transaction, digital behaviour and support information.

---

## Solution Summary

```text
CRM Data
Orders Data
Website Activity
Support Tickets
        |
        v
Data Cleaning and Feature Engineering
        |
        v
Customer 360 Table
        |
        v
Churn Risk Scoring
        |
        v
CLV and Segment Analysis
        |
        v
Retention Recommendations
        |
        v
Dashboard-Ready Outputs
```

---

## Key Features

### 1. Customer 360 Table

The main output is:

```text
data/gold/customer_360.csv
```

This table contains one row per customer with combined features from CRM, orders, website activity and support tickets.

### 2. Churn Prediction Dataset

The project creates a machine learning-ready dataset with churn-related features such as:

- Days since last order
- Days since last website session
- Total orders
- Total revenue
- Average order value
- Support ticket count
- Negative support tickets
- Loyalty membership
- Email opt-in status

### 3. Customer Lifetime Value Proxy

A simple CLV proxy is calculated using customer revenue and order frequency.

This helps identify customers who are both valuable and at risk.

### 4. Retention Recommendations

Each customer receives a suggested action such as:

- Priority retention offer
- Win-back campaign
- Personalised nurture journey
- Loyalty engagement

---

## Dataset Overview

This project uses synthetic sample data created for portfolio demonstration.

| Dataset | Description |
|---|---|
| `crm_customers.csv` | Customer profile, signup date, channel and loyalty status |
| `orders.csv` | Customer orders, order value and discounts |
| `website_activity.csv` | Website sessions, pages viewed and cart events |
| `support_tickets.csv` | Customer support issues, sentiment and resolution time |

---

## Customer 360 Features

| Feature Group | Example Features |
|---|---|
| CRM | tenure_days, acquisition_channel, state, loyalty_member |
| Orders | total_orders, total_revenue, avg_order_value, days_since_last_order |
| Website | total_sessions, avg_pages_viewed, cart_events, days_since_last_session |
| Support | support_tickets, negative_tickets, avg_resolution_days |
| AI Output | churn_probability, churn_risk_band, recommended_action |

---

## Machine Learning Approach

This project includes a churn modelling workflow using a Random Forest classifier and a structure that can be extended to XGBoost.

The main objective is not just to get a model score, but to practise the full analytics workflow:

1. Build customer-level features
2. Prepare a clean modelling table
3. Train a churn prediction model
4. Score customers by churn risk
5. Translate scores into business actions

### Model Target

```text
churned
```

### Model Features

```text
tenure_days
total_orders
total_revenue
avg_order_value
discount_rate
days_since_last_order
clv_proxy
total_sessions
avg_pages_viewed
avg_minutes_on_site
cart_events
days_since_last_session
support_tickets
negative_tickets
loyalty_member
email_opt_in
```

---

## Dashboard Plan

The project includes Power BI-ready outputs and a dashboard specification.

Recommended dashboard pages:

### Page 1: Customer Overview

- Total customers
- Average CLV
- Total revenue
- Customer segment distribution

### Page 2: Churn Risk

- High-risk customers
- Medium-risk customers
- Churn risk by segment
- Revenue at risk

### Page 3: Customer Lifetime Value

- CLV by segment
- CLV by acquisition channel
- High-value customers at risk

### Page 4: Retention Opportunities

- Recommended retention actions
- Customers for win-back campaigns
- Customers for loyalty offers
- CRM campaign target list

---

## Example Outputs

Charts are included in:

```text
outputs/charts/
```

Examples:

- `churn_risk_distribution.png`
- `clv_by_segment.png`
- `revenue_at_risk.png`
- `churn_by_segment.png`

---

## Repository Structure

```text
customer-360-churn-prediction-platform
│
├── README.md
├── PROJECT_SUMMARY.md
├── requirements.txt
│
├── architecture/
│   ├── architecture_diagram.md
│   └── data_model.md
│
├── data/
│   ├── raw/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── docs/
│   ├── business_requirements.md
│   ├── dashboard_spec.md
│   ├── model_card.md
│   └── retention_strategy.md
│
├── notebooks/
│
├── outputs/
│   └── charts/
│
├── powerbi/
│
├── sql/
│
├── src/
│
└── models/
```

---

## How to Run

```bash
pip install -r requirements.txt
python src/build_customer360.py
python src/train_churn_model.py
python src/score_customers.py
```

---

## Skills Demonstrated

This project demonstrates:

- Python data analysis
- SQL thinking
- Feature engineering
- Customer analytics
- Churn prediction
- CRM analytics
- Marketing analytics
- Dashboard planning
- Business recommendation writing
- End-to-end project documentation

---

## Business Recommendations

Based on the Customer 360 and churn scoring outputs:

1. Focus first on high-value customers with high churn risk.
2. Send win-back campaigns to inactive high-risk customers.
3. Use nurture campaigns for medium-risk customers before they become high risk.
4. Improve support response time for customers with negative ticket history.
5. Avoid giving discounts to all customers; target offers based on churn risk and CLV.
6. Use the churn scoring output as a CRM campaign list.

---

## What I Learned

Through this project, I practised:

- Combining multiple business data sources
- Creating a customer-level analytics table
- Thinking about churn from a business perspective
- Preparing data for machine learning
- Turning model outputs into practical business actions
- Structuring a GitHub project professionally

---

## Future Enhancements Added in This Version

I also added some practical extensions to make the project stronger while keeping it lightweight.

### Enhanced Customer Segmentation

Added:

```text
src/customer_segmentation.py
data/gold/customer_segments_v2.csv
outputs/charts/enhanced_customer_segments.png
```

This groups customers into business-friendly segments such as:

- High Value At Risk
- Loyal High Value
- At Risk Low Engagement
- Engaged Growth Customer
- Standard Customer

### Churn Driver Explainability

Added:

```text
src/model_explainability.py
models/feature_importance.csv
outputs/charts/churn_driver_importance.png
```

This creates a simple feature importance view to explain which behaviours are most connected with churn risk.

### CRM Activation Export

Added:

```text
src/create_crm_activation_export.py
crm_exports/crm_activation_list.csv
```

This creates a campaign-ready list that a CRM or marketing team could use for retention outreach.

### Streamlit Dashboard Concept

Added:

```text
app/streamlit_app.py
```

This provides a lightweight interactive app concept for exploring customer risk, CLV and retention actions.

Run with:

```bash
streamlit run app/streamlit_app.py
```


## Advanced Enhancements Implemented

This version includes the advanced improvements that were originally planned as future enhancements.

### XGBoost Model Training

Added:

```text
src/train_xgboost_churn_model.py
models/xgboost_model_metrics.json
```

The script uses XGBoost when available and includes a lightweight fallback so the project can still run locally.

### SHAP Explainability for Churn Drivers

Added:

```text
src/shap_explainability.py
models/shap_churn_driver_summary.csv
outputs/charts/shap_churn_driver_summary.png
```

This helps explain which customer behaviours are most connected with churn risk.

### K-Means Customer Segmentation

Added:

```text
src/kmeans_customer_segmentation.py
data/gold/kmeans_customer_segments.csv
models/kmeans_segment_profiles.csv
outputs/charts/kmeans_customer_segments.png
```

This groups customers into behaviour-based segments for CRM targeting.

### Power BI Dashboard Screenshots

Added:

```text
outputs/dashboard_mockups/customer_overview_dashboard.png
outputs/dashboard_mockups/churn_intelligence_dashboard.png
outputs/dashboard_mockups/retention_opportunities_dashboard.png
```

These are lightweight dashboard mockups that show how the Power BI report could look.

### Real CRM Activation Export

Added:

```text
crm_exports/crm_activation_export.csv
```

This file is campaign-ready and includes customer ID, churn risk, CLV, campaign name, priority, recommended channel and offer type.

### Model Monitoring

Added:

```text
monitoring/feature_drift_report.csv
monitoring/model_monitoring_metrics.json
src/model_monitoring.py
```

This shows how the churn model could be monitored after deployment.


## Future Improvements

In future versions, I would like to add:

- XGBoost model training
- SHAP explainability for churn drivers
- K-Means customer segmentation
- Power BI dashboard screenshots
- Real CRM activation export
- Model monitoring
- A Streamlit app for interactive churn scoring

---

## Resume Summary

**Customer 360 + Churn Prediction Platform**  
Built a customer analytics project combining CRM, orders, website activity and support ticket data into a Customer 360 table. Engineered churn prediction features, created CLV and churn risk outputs, and designed dashboard-ready datasets for customer retention analysis.
