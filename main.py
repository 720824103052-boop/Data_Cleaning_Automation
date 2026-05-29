import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dirty_data.csv")

print("Original Dataset")
print(df)

# ---------------- DATA CLEANING ----------------

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())

df["City"] = df["City"].fillna("Unknown")

df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Convert names to proper format
df["Name"] = df["Name"].str.title()

print("\nCleaned Dataset")
print(df)

# Save cleaned dataset
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned data saved as cleaned_data.csv")

# ---------------- REPORTING ----------------

print("\nDataset Summary")
print(df.describe())

# ---------------- VISUALIZATION ----------------

plt.figure(figsize=(8,6))

plt.bar(df["Name"], df["Salary"])

plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.title("Salary Report")

plt.show()