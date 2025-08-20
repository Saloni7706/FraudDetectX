# database.py
import sqlite3

def init_db():
    conn = sqlite3.connect('fraud.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS predictions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    claim_amount REAL,
                    claim_frequency INTEGER,
                    customer_age INTEGER,
                    past_fraud INTEGER,
                    result TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )''')
    conn.commit()
    conn.close()

def insert_prediction(claim_amount, claim_frequency, customer_age, past_fraud, result):
    conn = sqlite3.connect('fraud.db')
    c = conn.cursor()
    c.execute('''INSERT INTO predictions 
                 (claim_amount, claim_frequency, customer_age, past_fraud, result) 
                 VALUES (?, ?, ?, ?, ?)''', 
              (claim_amount, claim_frequency, customer_age, past_fraud, result))
    conn.commit()
    conn.close()
