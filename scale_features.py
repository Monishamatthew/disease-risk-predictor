import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import joblib

# Load the training and test sets
X_train = pd.read_csv('data/X_train.csv')
X_test = pd.read_csv('data/X_test.csv')

print("Original training set shape:", X_train.shape)
print("Original test set shape:", X_test.shape)

print("\nOriginal training features statistics:")
print(X_train.describe())

# Initialize StandardScaler
scaler = StandardScaler()

# Fit scaler on training data and transform both training and test sets
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Convert back to DataFrame for better readability
X_train_scaled = pd.DataFrame(X_train_scaled, columns=X_train.columns)
X_test_scaled = pd.DataFrame(X_test_scaled, columns=X_test.columns)

print("\nScaled training features statistics:")
print(X_train_scaled.describe())

print("\nScaled test features statistics:")
print(X_test_scaled.describe())

# Save the scaled datasets
X_train_scaled.to_csv('data/X_train_scaled.csv', index=False)
X_test_scaled.to_csv('data/X_test_scaled.csv', index=False)

# Save the scaler for future use
joblib.dump(scaler, 'data/scaler.pkl')

print("\nSaved files:")
print("- X_train_scaled.csv")
print("- X_test_scaled.csv")
print("- scaler.pkl (for future transformations)")

print("\nFirst 5 rows of scaled training features:")
print(X_train_scaled.head())

print("\nFirst 5 rows of scaled test features:")
print(X_test_scaled.head())

print("\nScaler parameters:")
print(f"Mean: {scaler.mean_}")
print(f"Scale: {scaler.scale_}")
