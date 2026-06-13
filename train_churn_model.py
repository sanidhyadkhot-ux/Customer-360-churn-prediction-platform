import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from config import GOLD_DIR

df=pd.read_csv(GOLD_DIR/'customer_360.csv')
features=['tenure_days','total_orders','total_revenue','avg_order_value','discount_rate','days_since_last_order','clv_proxy','total_sessions','avg_pages_viewed','avg_minutes_on_site','cart_events','days_since_last_session','support_tickets','negative_tickets','loyalty_member','email_opt_in']
X=df[features].fillna(0); y=df['churned']
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
model=RandomForestClassifier(n_estimators=150,max_depth=8,random_state=42).fit(Xtr,ytr)
print('ROC AUC:', round(roc_auc_score(yte,model.predict_proba(Xte)[:,1]),3))
