import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

# Load the features and target
X = pd.read_csv('data/X_features.csv')
y = pd.read_csv('data/y_target.csv')

print("Loaded features shape:", X.shape)
print("Loaded target shape:", y.shape)

# Convert y to Series (it's loaded as DataFrame with one column)
y = y.iloc[:, 0]

# Split into training and test sets (80:20)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.2, 
    random_state=42, 
    stratify=y  # Maintain class distribution
)

print("\nTraining set shape:")
print(f"X_train: {X_train.shape}")
print(f"y_train: {y_train.shape}")

print("\nTest set shape:")
print(f"X_test: {X_test.shape}")
print(f"y_test: {y_test.shape}")

print("\nTraining set target distribution:")
print(y_train.value_counts())
print(f"Training diabetes prevalence: {y_train.mean()*100:.1f}%")

print("\nTest set target distribution:")
print(y_test.value_counts())
print(f"Test diabetes prevalence: {y_test.mean()*100:.1f}%")

# Save the split datasets
X_train.to_csv('data/X_train.csv', index=False)
X_test.to_csv('data/X_test.csv', index=False)
y_train.to_csv('data/y_train.csv', index=False)
y_test.to_csv('data/y_test.csv', index=False)

print("\nSaved datasets:")
print("- X_train.csv")
print("- X_test.csv") 
print("- y_train.csv")
print("- y_test.csv")

# Display sample of training data
print("\nFirst 5 rows of training features:")
print(X_train.head())

print("\nFirst 5 rows of training target:")
print(y_train.head())
