import pandas as pd

# Load dataset
df = pd.read_csv("dataset/activity_log.csv")

# Calculate total activity
df["total_activity"] = (
    df["created"] +
    df["modified"] +
    df["deleted"] +
    df["renamed"]
)

# Label attack samples
df["label"] = (df["total_activity"] >= 50).astype(int)

# Remove helper column
df.drop(columns=["total_activity"], inplace=True)

# Save updated dataset
df.to_csv("dataset/activity_log.csv", index=False)

print("\nLabel counts:")
print(df["label"].value_counts())

print("\nDataset labeled successfully!")