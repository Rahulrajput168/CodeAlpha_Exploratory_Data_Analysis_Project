import pandas as pd

# Load dataset
df = pd.read_csv("dataset/netflix_titles.csv")

print("First 5 Rows")
print(df.head())

print("\nShape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

print("\nSummary")
print(df.describe(include='all'))