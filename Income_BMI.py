import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ========================
# Step 1: Load the dataset
# ========================
df = pd.read_excel("income_bmi_500.xlsx")

# ========================
# Step 2: Data Cleaning
# ========================
# Remove duplicates if any
df = df.drop_duplicates()

# Handle missing values (if any)
df = df.dropna()

# Ensure numeric columns are correct types
df['income_usd'] = pd.to_numeric(df['income_usd'], errors='coerce')
df['BMI'] = pd.to_numeric(df['BMI'], errors='coerce')

# Drop rows with NaN after conversion
df = df.dropna(subset=['income_usd','BMI'])

# ========================
# Step 3: Visualization Dashboard
# ========================
plt.figure(figsize=(14,10))

# Chart 1: Distribution of Income
plt.subplot(2,2,1)
sns.histplot(df['income_usd'], bins=30, kde=True)
plt.title("Income Distribution")

# Chart 2: BMI vs Income (Scatter)
plt.subplot(2,2,2)
sns.scatterplot(x='income_usd', y='BMI', hue='sex', data=df, alpha=0.7)
plt.title("BMI vs Income by Sex")

# Chart 3: Average Income by Education
plt.subplot(2,2,3)
sns.barplot(x='education', y='income_usd', data=df, estimator='mean', errorbar=None)
plt.xticks(rotation=30, ha='right')
plt.title("Average Income by Education Level")


# Chart 4: Overweight percentage by Region
plt.subplot(2,2,4)
overweight_counts = df.groupby(['region','overweight']).size().unstack()
(overweight_counts.div(overweight_counts.sum(axis=1), axis=0) * 100).plot(kind='bar', stacked=True, ax=plt.gca())
plt.title("Overweight % by Region")
plt.ylabel("Percentage")

plt.tight_layout()
plt.show()
