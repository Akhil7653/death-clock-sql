import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Demo training dataset
data = pd.DataFrame({
    "age": [20,30,40,50,60,70],
    "weight": [60,70,80,75,85,90],
    "stress": [2,4,6,7,8,9],
    "smoking": [0,2,5,10,15,20],  # smoking/cigs per day
    "alcohol": [0,50,100,200,300,400],
    "sugar": [20,30,40,50,60,70],
    "junk": [0,1,2,2,1,0],  
    "diabetic": [0,0,0,1,1,1],
    "depression": [0,0,1,1,1,1],
    "anxiety": [0,0,1,1,1,1],
    "sleep": [8,7,6,6,5,4],
    "life_expectancy": [85,80,75,70,65,60]
})

X = data.drop("life_expectancy", axis=1)
y = data["life_expectancy"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "death_model.pkl")

print("✅ Model trained & death_model.pkl saved.")
