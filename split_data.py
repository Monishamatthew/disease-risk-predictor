import pandas as pd
import numpy as np

# Load the cleaned dataset
df = pd.read_csv('data/diabetes_cleaned.csv')

print("Loaded cleaned dataset shape:", df.shape)
print("\nColumns:", list(df.columns))

# Split into features (X) and target (y)
X = df.drop('Outcome', axis=1)  # All columns except Outcome
y = df['Outcome']              # Only the Outcome column

print("\nFeatures (X) shape:", X.shape)
print("Target (y) shape:", y.shape)

print("\nFeature columns:")
print(list(X.columns))

print("\nFirst 5 rows of features (X):")
print(X.head())

print("\nFirst 5 rows of target (y):")
print(y.head())

print("\nTarget distribution:")
print(y.value_counts())
print(f"Diabetes prevalence: {y.mean()*100:.1f}%")

# Save the split datasets
X.to_csv('data/X_features.csv', index=False)
y.to_csv('data/y_target.csv', index=False)

print("\nSaved features to 'data/X_features.csv'")
print("Saved target to 'data/y_target.csv'")

# Display basic statistics for features
print("\nFeatures summary statistics:")
print(X.describe())
