import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

# Dummy Data Generation
data = {
    'claim_amount': np.random.uniform(1000, 10000, 100),
    'claim_frequency': np.random.randint(1, 5, 100),
    'customer_age': np.random.randint(20, 70, 100),
    'past_fraud': np.random.randint(0, 2, 100),
    'is_fraud': np.random.randint(0, 2, 100)
}
df = pd.DataFrame(data)

# Features & Labels
X = df[['claim_amount', 'claim_frequency', 'customer_age', 'past_fraud']]
y = df['is_fraud']

# Train Model
model = RandomForestClassifier()
model.fit(X, y)

# Ensure model folder exists
os.makedirs('model', exist_ok=True)

# Save Model
with open('model/fraud_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✅ Model trained and saved as fraud_model.pkl")