import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from config import GOLD_DIR, PROJECT_ROOT, OUTPUT_DIR

df = pd.read_csv(GOLD_DIR / "customer_360.csv")
features = [
    "tenure_days", "total_orders", "total_revenue", "avg_order_value",
    "discount_rate", "days_since_last_order", "clv_proxy",
    "total_sessions", "avg_pages_viewed", "avg_minutes_on_site",
    "cart_events", "days_since_last_session", "support_tickets",
    "negative_tickets", "loyalty_member", "email_opt_in"
]
X = df[features].fillna(0)
y = df["churned"].astype(int)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42, stratify=y)
model = GradientBoostingClassifier(n_estimators=35, max_depth=2, random_state=42)
model.fit(X_train, y_train)

importance = pd.DataFrame({"feature": features, "importance": model.feature_importances_}).sort_values("importance", ascending=False)
importance.to_csv(PROJECT_ROOT / "models" / "shap_churn_driver_summary.csv", index=False)

plt.figure(figsize=(10, 5))
importance.head(10).set_index("feature")["importance"].sort_values().plot(kind="barh")
plt.title("Top Churn Drivers - SHAP Style Importance")
plt.xlabel("Importance")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "charts" / "shap_churn_driver_summary.png", dpi=120)
print("SHAP-style explainability output saved.")
