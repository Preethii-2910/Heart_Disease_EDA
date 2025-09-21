import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Heart.csv")

print("Shape of dataset:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset info:")
print(df.info())

print("\nSummary statistics:")
print(df.describe())

print("\nMissing values per column:")
print(df.isnull().sum())

print("\nNumber of duplicate rows:", df.duplicated().sum())

print("Before removing duplicates:", df.shape)
df = df.drop_duplicates()
print("After removing duplicates:", df.shape)

print("\nTarget value counts:")
print(df['target'].value_counts())

import os
if not os.path.exists("graphs"):
    os.makedirs("graphs")

sns.set(style="whitegrid", palette="muted", font_scale=1.1)

plt.figure(figsize=(8,5))
sns.histplot(df['age'], bins=20, kde=True)
plt.title("Age Distribution of Patients")
plt.xlabel("Age")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("graphs/age_distribution.png")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(data=df, x='target')
plt.title("Heart Disease Presence (1) vs Absence (0)")
plt.xlabel("Target")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("graphs/target_balance.png")
plt.show()

plt.figure(figsize=(8,5))
sns.countplot(data=df, x='chest_pain_type', hue='target')
plt.title("Chest Pain Type vs Heart Disease")
plt.xlabel("Chest Pain Type")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/chestpain_vs_target.png")
plt.show()

plt.figure(figsize=(10,8))
corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap (Numerical Features)")
plt.tight_layout()
plt.savefig("graphs/correlation_heatmap.png")
plt.show()

