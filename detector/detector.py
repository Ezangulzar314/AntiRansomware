import pandas as pd
import joblib
import time

# Load the trained model
model = joblib.load("models/ransomware_model.pkl")

print("🤖 AI Detector Started...\n")

while True:
    try:
        # Read the latest activity from the CSV
        df = pd.read_csv("dataset/activity_log.csv")

        if len(df) == 0:
            time.sleep(5)
            continue

        latest = df.iloc[-1]

        features = [[
            latest["created"],
            latest["modified"],
            latest["deleted"],
            latest["renamed"]
        ]]

        prediction = model.predict(features)[0]

        print("\n------------------------------")
        print("Created :", latest["created"])
        print("Modified:", latest["modified"])
        print("Deleted :", latest["deleted"])
        print("Renamed :", latest["renamed"])

        if prediction == 1:
            print("\n🚨 RANSOMWARE DETECTED 🚨")
        else:
            print("\n✅ Normal Activity")

        time.sleep(5)

    except Exception as e:
        print(e)
        time.sleep(5)