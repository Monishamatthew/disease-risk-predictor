import pandas as pd
import numpy as np

# Load the diabetes dataset
df = pd.read_csv('data/diabetes.csv')

print("Original dataset shape:", df.shape)
print("\nChecking for invalid zeros in specified features...")

# Features to clean (where 0 is invalid)
features_to_clean = ['Glucose', 'BloodPressure', 'BMI', 'Insulin']

# Check for zeros in each feature
for feature in features_to_clean:
    zero_count = (df[feature] == 0).sum()
    print(f"{feature}: {zero_count} zeros ({zero_count/len(df)*100:.1f}%)")

print("\nReplacing invalid zeros with median values...")

# Replace zeros with median for each feature
for feature in features_to_clean:
    # Calculate median excluding zeros
    median_value = df[df[feature] != 0][feature].median()
    
    # Count zeros before replacement
    zero_count = (df[feature] == 0).sum()
    
    # Replace zeros with median
    df.loc[df[feature] == 0, feature] = median_value
    
    print(f"{feature}: Replaced {zero_count} zeros with median {median_value:.2f}")

print("\nVerifying no zeros remain...")
for feature in features_to_clean:
    zero_count = (df[feature] == 0).sum()
    print(f"{feature}: {zero_count} zeros")

# Save the cleaned dataset
df.to_csv('data/diabetes_cleaned.csv', index=False)
print("\nCleaned dataset saved as 'data/diabetes_cleaned.csv'")

# Display summary statistics after cleaning
print("\nSummary statistics after cleaning:")
print(df[features_to_clean].describe())

print("\nFirst 5 rows of cleaned dataset:")
print(df.head())
