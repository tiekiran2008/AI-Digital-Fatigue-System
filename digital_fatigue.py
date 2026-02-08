# STEP 1: Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# STEP 2: Load CSV data
df = pd.read_csv("digital_fatigue_data.csv")

print("Data loaded successfully!")
print(df.head())

# STEP 3: Normalize values
df["screen_norm"] = df["screen_time_minutes"] / df["screen_time_minutes"].max()
df["tired_norm"] = df["tiredness_level"] / 5
df["focus_norm"] = df["focus_level"] / 5

# STEP 4: Calculate fatigue score
df["fatigue_score"] = (
    (0.5 * df["screen_norm"]) +
    (0.3 * df["tired_norm"]) -
    (0.2 * df["focus_norm"])
) * 100

print("\nFatigue Scores:")
print(df[["date", "fatigue_score"]])

# STEP 5: Plot fatigue graph
plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["fatigue_score"])
plt.xlabel("Date")
plt.ylabel("Fatigue Score")
plt.title("Digital Fatigue Over Time")
plt.xticks(rotation=45)
plt.show()

# STEP 6: AI Recommendation
avg_fatigue = df["fatigue_score"].mean()

print("\nAI Recommendation:")
if avg_fatigue > 70:
    print("High fatigue: Work 45 min, break 15 min")
elif avg_fatigue > 50:
    print("Moderate fatigue: Work 50 min, break 10 min")
else:
    print("Low fatigue: You are doing well!")
