import json
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from config import GOLD_DIR, PROJECT_ROOT

df = pd.read_csv(GOLD_DIR / "customer_360.csv")
features = [
    "tenure_days", "total_orders", "total_revenue", "avg_order_value",
    "discount_rate", "days_since_last_order", "clv_proxy",
    "total_sessions", "avg_pages_viewed", "avg_minutes_on_site",
    "cart_events", "days_since_last_session", "support_tickets",
    "negative_tickets", "loyalty_member", "email_opt_in"
]
X = df[features].fillna(0)
baseline, current = train_test_split(X, test_size=0.25, random_state=42)
monitor = pd.DataFrame({"feature": features, "baseline_mean": baseline.mean().values, "current_mean": current.mean().values})
monitor["absolute_mean_difference"] = np.abs(monitor["baseline_mean"] - monitor["current_mean"])
monitor["drift_flag"] = np.where(monitor["absolute_mean_difference"] > monitor["absolute_mean_difference"].quantile(0.85), "Review", "OK")
monitor.to_csv(PROJECT_ROOT / "monitoring" / "feature_drift_report.csv", index=False)
(PROJECT_ROOT / "monitoring" / "model_monitoring_metrics.json").write_text(json.dumps({"monthly_checks": ["ROC AUC", "feature drift", "churn rate drift", "campaign conversion"]}, indent=2))
print("Model monitoring report saved.")
