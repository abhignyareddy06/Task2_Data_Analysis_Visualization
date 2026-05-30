import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("cleaned_dataset.csv")

# -----------------------------
# DATASET OVERVIEW
# -----------------------------
print("First 5 Rows")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nSummary Statistics")
print(df.describe())

# -----------------------------
# GRAPH 1 - Sales by Category
# -----------------------------
plt.figure(figsize=(8,5))
sns.barplot(x='Category', y='Sales', data=df)

plt.title("Sales by Category")
plt.xticks(rotation=45)

plt.savefig("sales_by_category.png")

plt.show()

# -----------------------------
# GRAPH 2 - Sales by Sub-Category
# -----------------------------
plt.figure(figsize=(10,5))
sns.barplot(x='Sub-Category', y='Sales', data=df)

plt.title("Sales by Sub-Category")
plt.xticks(rotation=90)

plt.savefig("sales_by_subcategory.png")

plt.show()

# -----------------------------
# GRAPH 3 - Sales Distribution
# -----------------------------
plt.figure(figsize=(8,5))
sns.histplot(df['Sales'], bins=30)

plt.title("Sales Distribution")

plt.savefig("sales_distribution.png")

plt.show()

# -----------------------------
# GRAPH 4 - Correlation Heatmap
# -----------------------------
plt.figure(figsize=(8,5))

numeric_df = df.select_dtypes(include=['float64', 'int64'])

sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')

plt.title("Correlation Heatmap")

plt.savefig("correlation_heatmap.png")

plt.show()

# -----------------------------
# SUPERSTORE SALES DASHBOARD
# -----------------------------
fig = plt.figure(figsize=(14,8))

fig.suptitle("Superstore Sales Dashboard", fontsize=20)

# Dashboard Graph 1
plt.subplot(2,2,1)
sns.barplot(x='Category', y='Sales', data=df)
plt.title("Sales by Category")
plt.xticks(rotation=45)

# Dashboard Graph 2
plt.subplot(2,2,2)
sns.histplot(df['Sales'], bins=30)
plt.title("Sales Distribution")

# Dashboard Graph 3
plt.subplot(2,2,3)
sns.barplot(x='Sub-Category', y='Sales', data=df)
plt.title("Sales by Sub-Category")
plt.xticks(rotation=90)

# Dashboard Graph 4
plt.subplot(2,2,4)

sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')

plt.title("Correlation Heatmap")

# Save Dashboard
plt.tight_layout()

#plt.savefig("superstore_sales_dashboard.png")

plt.show()

print("EDA Completed Successfully!")