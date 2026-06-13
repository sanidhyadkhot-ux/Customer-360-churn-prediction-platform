import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, accuracy_score, precision_score, recall_score, f1_score
from sklearn.ensemble import GradientBoostingClassifier
from config import GOLD_DIR, PROJECT_ROOT

try:
    from xgboost import XGBClassifier
    MODEL_AVAILABLE = True
except Exception:
    XGBClassifier = None
    MODEL_AVAILABLE = False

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
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

if MODEL_AVAILABLE:
    model = XGBClassifier(n_estimators=35, max_depth=3, learning_rate=0.08, eval_metric="logloss", random_state=42, n_jobs=1)
    model_name = "XGBoost"
else:
    model = GradientBoostingClassifier(n_estimators=35, learning_rate=0.08, max_depth=2, random_state=42)
    model_name = "GradientBoosting fallback"

model.fit(X_train, y_train)
probs = model.predict_proba(X_test)[:, 1]
preds = (probs >= 0.5).astype(int)

metrics = {
    "model_name": model_name,
    "roc_auc": round(float(roc_auc_score(y_test, probs)), 3),
    "accuracy": round(float(accuracy_score(y_test, preds)), 3),
    "precision": round(float(precision_score(y_test, preds, zero_division=0)), 3),
    "recall": round(float(recall_score(y_test, preds, zero_division=0)), 3),
    "f1": round(float(f1_score(y_test, preds, zero_division=0)), 3)
}
(PROJECT_ROOT / "models" / "xgboost_model_metrics.json").write_text(json.dumps(metrics, indent=2))
print(metrics)
