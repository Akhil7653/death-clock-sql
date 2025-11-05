from flask import Flask, render_template, request, jsonify
import joblib, sqlite3, numpy as np
from datetime import datetime

app = Flask(__name__)
model = joblib.load("death_model.pkl")

conn = sqlite3.connect("death_history.db", check_same_thread=False)
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS history (
name TEXT, age INT, predicted_age REAL, death_year INT
)
""")
conn.commit()

def encode_junk(food):
    return {"daily":0, "occasionally":1, "monthly":2}[food]

@app.route("/")
def home():
    rows = c.execute("SELECT * FROM history ORDER BY ROWID DESC LIMIT 5").fetchall()
    return render_template("index.html", history=rows)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.form

    age = float(data["age"])
    weight = float(data["weight"])
    stress = float(data["stress"])
    smoking = float(data["smoking"])
    alcohol = float(data["alcohol"])
    sugar = float(data["sugar"])
    junk = encode_junk(data["junk"])
    diabetic = 1 if data["diabetic"] == "yes" else 0
    depression = 1 if data["depression"] == "yes" else 0
    anxiety = 1 if data["anxiety"] == "yes" else 0
    sleep = float(data["sleep"])

    X = np.array([[age, weight, stress, smoking, alcohol, sugar, junk, diabetic, depression, anxiety, sleep]])
    predicted_age = model.predict(X)[0]

    current_year = datetime.now().year
    death_year = int(current_year + (predicted_age - age))

    c.execute("INSERT INTO history VALUES (?, ?, ?, ?)",
             (data["name"], age, predicted_age, death_year))
    conn.commit()

    return jsonify({
        "predicted_age": round(predicted_age,2),
        "death_year": death_year,
        "message": "CHILL, DEATH WILL STILL COME AFTER ALL PRECAUTIONS 💀"
    })

if __name__ == "__main__":
    app.run(debug=True)
