from flask import Flask, render_template, request
import pickle
import numpy as np
from database import init_db, insert_prediction

app = Flask(__name__)
model = pickle.load(open('model/fraud_model.pkl', 'rb'))

# DB Init
init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    claim_amount = float(request.form['claim_amount'])
    claim_frequency = int(request.form['claim_frequency'])
    customer_age = int(request.form['customer_age'])
    past_fraud = int(request.form['past_fraud'])

    features = np.array([[claim_amount, claim_frequency, customer_age, past_fraud]])
    prediction = model.predict(features)[0]
    result = "Fraudulent Claim ❌" if prediction == 1 else "Genuine Claim ✅"

    insert_prediction(claim_amount, claim_frequency, customer_age, past_fraud, result)

    return render_template('index.html', prediction=result)

if __name__ == '__main__':
    app.run(debug=True)
