import pandas as pd
import numpy as np

# Load the diabetes dataset
df = pd.read_csv('data/diabetes.csv')

# Display basic information about the dataset
print("Dataset loaded successfully!")
print(f"Shape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset info:")
df.info()

print("\nBasic statistics:")
print(df.describe())

print("\nTarget variable distribution:")
print(df['Outcome'].value_counts())
print(f"Diabetes prevalence: {df['Outcome'].mean()*100:.1f}%")
