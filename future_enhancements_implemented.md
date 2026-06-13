# Future Enhancements Implemented

This version adds practical future enhancements while keeping the project lightweight and under 25 MB.

## 1. Enhanced Customer Segmentation

File:

```text
src/customer_segmentation.py
```

Output:

```text
data/gold/customer_segments_v2.csv
outputs/charts/enhanced_customer_segments.png
```

Purpose:

Groups customers into practical business segments such as:

- High Value At Risk
- Loyal High Value
- At Risk Low Engagement
- Engaged Growth Customer
- Standard Customer

## 2. Model Explainability Proxy

File:

```text
src/model_explainability.py
```

Output:

```text
models/feature_importance.csv
outputs/charts/churn_driver_importance.png
```

Purpose:

Creates a simple churn driver importance view to explain which features are most related to churn probability.

## 3. CRM Activation Export

File:

```text
src/create_crm_activation_export.py
```

Output:

```text
crm_exports/crm_activation_list.csv
```

Purpose:

Creates a campaign-ready customer list with churn risk, CLV and campaign priority.

## 4. Streamlit Dashboard App

File:

```text
app/streamlit_app.py
```

Purpose:

Provides a lightweight interactive app concept for exploring churn risk and customer retention opportunities.

Run with:

```bash
streamlit run app/streamlit_app.py
```

## 5. Future XGBoost and SHAP Roadmap

This project keeps dependencies lightweight, but the modelling design is ready to extend with:

- XGBoost
- SHAP explainability
- Model monitoring
- Campaign uplift modelling
