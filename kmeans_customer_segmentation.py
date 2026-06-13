import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from config import GOLD_DIR, PROJECT_ROOT

df = pd.read_csv(GOLD_DIR / "customer_360.csv")
features = ["clv_proxy", "total_orders", "days_since_last_order", "total_sessions", "support_tickets", "churn_probability"]
X = df[features].fillna(0)
scaler = StandardScaler()
scaled = scaler.fit_transform(X)
kmeans = KMeans(n_clusters=5, random_state=42, n_init=5)
df["kmeans_segment"] = kmeans.fit_predict(scaled)
df[["customer_id", "kmeans_segment", "clv_proxy", "churn_probability", "churn_risk_band"]].to_csv(GOLD_DIR / "kmeans_customer_segments.csv", index=False)
print("K-Means customer segments saved.")
