import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Create visualizations folder
os.makedirs("visualizations", exist_ok=True)


# --------------------------------------------------
# 1. LOAD DATASET
# --------------------------------------------------

# Load Seaborn's built-in restaurant tips dataset
df = sns.load_dataset("tips")


# --------------------------------------------------
# 2. DATA EXPLORATION
# --------------------------------------------------

print("=== DATA EXPLORATION ===")

print("\n--- Dataset Info ---")
df.info()

print("\n--- Summary Statistics ---")
print(df.describe())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())


# --------------------------------------------------
# 3. DATA CLEANING
# --------------------------------------------------

# Remove duplicate records
df = df.drop_duplicates()

# Remove rows containing missing values
df = df.dropna()

print(f"\nData cleaning completed. Total clean records: {len(df)}")


# --------------------------------------------------
# 4. DATA VISUALIZATION
# --------------------------------------------------

sns.set_theme(style="whitegrid")


# A. Total Bill Distribution
plt.figure(figsize=(6, 4))

sns.histplot(
    df["total_bill"],
    kde=True
)

plt.title("Distribution of Total Bill")
plt.xlabel("Total Bill ($)")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(
    "visualizations/total_bill_distribution.png"
)

plt.close()


# B. Average Tip by Day
plt.figure(figsize=(6, 4))

sns.barplot(
    data=df,
    x="day",
    y="tip",
    hue="day",
    legend=False,
    errorbar=None
)

plt.title("Average Tip by Day")
plt.xlabel("Day")
plt.ylabel("Average Tip ($)")
plt.tight_layout()

plt.savefig(
    "visualizations/average_tip_by_day.png"
)

plt.close()


# C. Total Bill vs Tip
plt.figure(figsize=(6, 4))

sns.scatterplot(
    data=df,
    x="total_bill",
    y="tip",
    hue="smoker"
)

plt.title("Total Bill vs Tip by Smoking Status")
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.tight_layout()

plt.savefig(
    "visualizations/total_bill_vs_tip.png"
)

plt.close()


# D. Tip by Meal Time
plt.figure(figsize=(6, 4))

sns.boxplot(
    data=df,
    x="time",
    y="tip",
    hue="time",
    legend=False
)

plt.title("Tip Distribution by Meal Time")
plt.xlabel("Meal Time")
plt.ylabel("Tip ($)")
plt.tight_layout()

plt.savefig(
    "visualizations/tip_by_meal_time.png"
)

plt.close()


# --------------------------------------------------
# 5. DATA INSIGHTS
# --------------------------------------------------

# Calculate average tip percentage
avg_tip_pct = (
    df["tip"] / df["total_bill"]
).mean() * 100


# Calculate average tip for lunch
lunch_avg_tip = (
    df[df["time"] == "Lunch"]["tip"]
    .mean()
)


# Calculate average tip for dinner
dinner_avg_tip = (
    df[df["time"] == "Dinner"]["tip"]
    .mean()
)


# Find the day with the highest average tip
highest_tip_day = (
    df.groupby(
        "day",
        observed=False
    )["tip"]
    .mean()
    .idxmax()
)


# Calculate correlation between bill and tip
correlation = df["total_bill"].corr(df["tip"])


# Display insights
print("\n=== DATA INSIGHTS ===")

print(
    f"1. The average tip is approximately "
    f"{avg_tip_pct:.1f}% of the total bill."
)

print(
    f"2. Dinner has a higher average tip "
    f"(${dinner_avg_tip:.2f}) than Lunch "
    f"(${lunch_avg_tip:.2f})."
)

print(
    f"3. {highest_tip_day} has the highest "
    f"average tip among the days."
)

print(
    f"4. Total bill and tip have a strong "
    f"positive correlation ({correlation:.2f})."
)

print("\nAnalysis completed successfully.")