import joblib
import numpy as np

model = joblib.load("iot_model.pkl")
res = model.predict(np.array([[226.2,1.89,95.32,6.96]]))

if res[0]==0:
    print("No Fault")
else:
    print("Fault")