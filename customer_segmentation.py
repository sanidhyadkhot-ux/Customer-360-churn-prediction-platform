import pandas as pd
import numpy as np
from config import GOLD_DIR, PROJECT_ROOT

df = pd.read_csv(GOLD_DIR / "customer_360.csv")

df["value_score"] = pd.qcut(df["clv_proxy"].rank(method="first"), 3, labels=["Low Value", "Mid Value", "High Value"])
df["engagement_score"] = pd.qcut((-df["days_since_last_session"]).rank(method="first"), 3, labels=["Low Engagement", "Medium Engagement", "High Engagement"])

df["customer_segment_v2"] = np.select(
    [
        (df["value_score"] == "High Value") & (df["churn_risk_band"] == "High"),
        (df["value_score"] == "High Value"),
        (df["churn_risk_band"] == "High"),
        (df["engagement_score"] == "High Engagement"),
    ],
    [
        "High Value At Risk",
        "Loyal High Value",
        "At Risk Low Engagement",
        "Engaged Growth Customer",
    ],
    default="Standard Customer"
)

output = df[["customer_id", "customer_segment_v2", "value_score", "engagement_score", "churn_risk_band", "clv_proxy"]]
output.to_csv(GOLD_DIR / "customer_segments_v2.csv", index=False)

print("Enhanced customer segmentation saved to data/gold/customer_segments_v2.csv")
