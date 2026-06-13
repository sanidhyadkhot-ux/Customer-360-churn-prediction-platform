import pandas as pd
import matplotlib.pyplot as plt
from config import GOLD_DIR, OUTPUT_DIR, PROJECT_ROOT

df = pd.read_csv(GOLD_DIR / "customer_360.csv")

features = [
    "days_since_last_order",
    "days_since_last_session",
    "negative_tickets",
    "support_tickets",
    "total_orders",
    "clv_proxy",
    "loyalty_member",
    "email_opt_in",
]

importance = []
for feature in features:
    score = abs(pd.to_numeric(df[feature], errors="coerce").fillna(0).corr(df["churn_probability"]))
    importance.append({"feature": feature, "importance": score})

imp = pd.DataFrame(importance).sort_values("importance", ascending=False)
imp.to_csv(PROJECT_ROOT / "models" / "feature_importance.csv", index=False)

plt.figure(figsize=(9, 5))
imp.set_index("feature")["importance"].plot(kind="bar")
plt.title("Churn Driver Importance Proxy")
plt.xlabel("Feature")
plt.ylabel("Importance")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "charts" / "churn_driver_importance.png", dpi=120)

print("Feature importance output saved.")
