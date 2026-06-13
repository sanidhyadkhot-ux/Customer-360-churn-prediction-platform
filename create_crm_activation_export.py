import pandas as pd
import numpy as np
from config import GOLD_DIR, PROJECT_ROOT

df = pd.read_csv(GOLD_DIR / "customer_360.csv")

df["campaign_priority"] = np.select(
    [
        (df["churn_risk_band"] == "High") & (df["clv_proxy"] > df["clv_proxy"].median()),
        df["churn_risk_band"] == "High",
        df["churn_risk_band"] == "Medium",
    ],
    ["P1 - Immediate Save Offer", "P2 - Win Back", "P3 - Nurture"],
    default="P4 - Loyalty Maintain",
)

output = df[["customer_id", "churn_probability", "churn_risk_band", "clv_proxy", "recommended_action", "campaign_priority"]]
output.to_csv(PROJECT_ROOT / "crm_exports" / "crm_activation_list.csv", index=False)

print("CRM activation export saved to crm_exports/crm_activation_list.csv")
