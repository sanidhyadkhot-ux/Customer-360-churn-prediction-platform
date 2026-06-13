import pandas as pd
from config import GOLD_DIR
df=pd.read_csv(GOLD_DIR/'customer_360.csv')
df[['customer_id','churn_probability','churn_risk_band','recommended_action']].to_csv(GOLD_DIR/'churn_scoring_output.csv',index=False)
print('Churn scores saved.')
