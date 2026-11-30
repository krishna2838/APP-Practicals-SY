# Experiment 12: Exploratory Data Analysis on a customer churn dataset

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("customer_churn.csv")

print("First Five Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing numeric values with column means
for col in df.select_dtypes(include=np.number).columns:
    df[col] = df[col].fillna(df[col].mean())

# Fill missing text values with the most frequent value
for col in df.select_dtypes(exclude=np.number).columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0])

# Remove duplicate rows
df = df.drop_duplicates()

print("\nDescriptive Statistics:")
print(df.describe())

# Plot histograms for numeric columns
df.select_dtypes(include=np.number).hist(figsize=(10, 8))
plt.tight_layout()
plt.show()

# Display correlation heatmap
numeric_df = df.select_dtypes(include=np.number)
if not numeric_df.empty:
    sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.show()

print("EDA Completed Successfully.")
