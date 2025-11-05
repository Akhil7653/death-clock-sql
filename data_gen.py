import pandas as pd
import numpy as np

np.random.seed(42)

data = {
    "age": np.random.randint(18,90,500),
    "gender": np.random.randint(0,2,500),
    "smoking": np.random.randint(0,3,500),
    "bmi": np.random.uniform(15,40,500),
    "exercise": np.random.randint(0,10,500),
    "alcohol": np.random.randint(0,10,500),
    "chronic": np.random.randint(0,2,500),
}

df = pd.DataFrame(data)
df["years_left"] = 100 - df["age"] - (df["smoking"]*2) - (df["chronic"]*5) + (df["exercise"]*0.3)
df.to_csv("data.csv", index=False)

print("✅ Fake data created: data.csv")
