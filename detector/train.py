import glob

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

data = pd.read_csv(glob.glob("data/Friday*DDos*.csv")[0])
data.columns = data.columns.str.strip()
data = data.replace([np.inf, -np.inf], np.nan).dropna().drop_duplicates()

X = data.drop(columns=["Label", "Destination Port"])
y = (data["Label"] != "BENIGN").astype(int)  # 1 = attack
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42)

model = RandomForestClassifier(n_estimators=50, max_depth=15, n_jobs=-1, random_state=42)
model.fit(X_train, y_train)
print(classification_report(y_test, model.predict(X_test), digits=4))
joblib.dump(model, "detector/model.joblib", compress=3)

# Demo rows the model has not trained on; device names are assigned by us
normal = X_test[y_test == 0].sample(4, random_state=1)
attack = X_test[y_test == 1].sample(1, random_state=1)
demo = pd.concat([normal.iloc[:2], attack, normal.iloc[2:]])
demo.insert(0, "source", ["Laptop-1", "Laptop-2", "Laptop-3", "WebServer", "AppServer"])
demo.insert(1, "destination", ["WebServer", "FileServer", "WebServer", "AppServer", "Database"])
demo.to_csv("data/sample_traffic.csv", index=False)
print("Model and demo data saved")