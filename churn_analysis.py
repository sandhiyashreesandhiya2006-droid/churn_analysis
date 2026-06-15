import pandas as pd

# Dataset load
df = pd.read_csv(r"C:/Users/hp/Downloads/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# First 5 rows
print(df.head())

# Rows & Columns
print("\nShape:")
print(df.shape)

# Column names
print("\nColumns:")
print(df.columns)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Churn count
print("\nChurn Distribution:")
print(df['Churn'].value_counts())

import pandas as pd

df = pd.read_csv(r"C:/Users/hp/Downloads/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Churn Rate
churn_rate = (df['Churn'].value_counts(normalize=True) * 100)

print("\nChurn Rate (%)")
print(churn_rate)

# Contract vs Churn
print("\nContract vs Churn")
print(pd.crosstab(df['Contract'], df['Churn']))

# Gender vs Churn
print("\nGender vs Churn")
print(pd.crosstab(df['gender'], df['Churn']))

import matplotlib.pyplot as plt
import seaborn as sns

# Churn Count Plot
sns.countplot(x='Churn', data=df)
plt.title('Customer Churn Distribution')
plt.show()

# Gender vs Churn
sns.countplot(x='gender', hue='Churn', data=df)
plt.title('Gender vs Churn')
plt.show()

# Contract vs Churn
sns.countplot(x='Contract', hue='Churn', data=df)
plt.title('Contract Type vs Churn')
plt.xticks(rotation=15)
plt.show()


sns.histplot(df['tenure'], bins=20)
plt.title('Customer Tenure Distribution')
plt.show()


df['MonthlyCharges'] = pd.to_numeric(df['MonthlyCharges'])

sns.boxplot(x='Churn', y='MonthlyCharges', data=df)
plt.title('Monthly Charges vs Churn')
plt.show()

