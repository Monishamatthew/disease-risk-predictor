"""
Logistic Regression Demo for Diabetes Prediction

This script demonstrates how to:
1. Import and use LogisticRegression from scikit-learn
2. Train a model on diabetes data
3. Make predictions on new data
4. Evaluate model performance
"""

import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
import joblib

# === 1. IMPORT LOGISTIC REGRESSION ===
print("=== LOGISTIC REGRESSION DEMO ===")
print("Importing LogisticRegression from scikit-learn...")
from sklearn.linear_model import LogisticRegression

# === 2. LOAD AND PREPARE DATA ===
print("\nLoading diabetes dataset...")
try:
    # Try to load preprocessed data
    X_train = pd.read_csv('data/X_train.csv')
    X_test = pd.read_csv('data/X_test.csv')
    y_train = pd.read_csv('data/y_train.csv').iloc[:, 0]
    y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]
    print("Loaded preprocessed data successfully!")
except FileNotFoundError:
    print("Preprocessed data not found. Using sample data...")
    # Create sample diabetes data for demonstration
    np.random.seed(42)
    n_samples = 768
    
    # Generate sample features (similar to Pima Indians Diabetes dataset)
    X = pd.DataFrame({
        'pregnancies': np.random.randint(0, 18, n_samples),
        'glucose': np.random.normal(120, 30, n_samples),
        'blood_pressure': np.random.normal(70, 12, n_samples),
        'skin_thickness': np.random.normal(20, 8, n_samples),
        'insulin': np.random.normal(80, 50, n_samples),
        'bmi': np.random.normal(32, 6, n_samples),
        'diabetes_pedigree': np.random.exponential(0.5, n_samples),
        'age': np.random.randint(21, 81, n_samples)
    })
    
    # Generate target based on risk factors
    risk_score = (X['glucose'] > 140).astype(int) + \
                 (X['bmi'] > 30).astype(int) + \
                 (X['age'] > 50).astype(int) + \
                 (X['diabetes_pedigree'] > 0.8).astype(int)
    y = (risk_score >= 2).astype(int)
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

print(f"Training set: {X_train.shape[0]} samples")
print(f"Test set: {X_test.shape[0]} samples")
print(f"Features: {list(X_train.columns)}")

# === 3. CREATE AND TRAIN LOGISTIC REGRESSION MODEL ===
print("\nTraining Logistic Regression model...")

# Initialize Logistic Regression with specific parameters
model = LogisticRegression(
    random_state=42,
    max_iter=1000,
    solver='liblinear',
    class_weight='balanced'
)

print(f"Model parameters:")
print(f"- Solver: {model.solver}")
print(f"- Max iterations: {model.max_iter}")
print(f"- Random state: {model.random_state}")

# Train the model
model.fit(X_train, y_train)
print("✓ Model training completed!")

# === 4. MAKE PREDICTIONS ===
print("\nMaking predictions...")

# Predict on training set
y_train_pred = model.predict(X_train)
y_train_proba = model.predict_proba(X_train)[:, 1]

# Predict on test set
y_test_pred = model.predict(X_test)
y_test_proba = model.predict_proba(X_test)[:, 1]

# === 5. EVALUATE MODEL ===
print("\n=== MODEL EVALUATION ===")

# Training performance
train_accuracy = accuracy_score(y_train, y_train_pred)
print(f"Training Accuracy: {train_accuracy:.4f} ({train_accuracy:.1%})")

# Test performance
test_accuracy = accuracy_score(y_test, y_test_pred)
print(f"Test Accuracy: {test_accuracy:.4f} ({test_accuracy:.1%})")

# Detailed classification report
print("\nClassification Report (Test Set):")
print(classification_report(y_test, y_test_pred, target_names=['No Diabetes', 'Diabetes']))

# === 6. FEATURE IMPORTANCE ===
print("\n=== FEATURE IMPORTANCE ===")
feature_names = X_train.columns
coefficients = model.coef_[0]

feature_importance = pd.DataFrame({
    'Feature': feature_names,
    'Coefficient': coefficients,
    'Abs_Coefficient': np.abs(coefficients)
}).sort_values('Abs_Coefficient', ascending=False)

print("Features ranked by importance:")
for idx, row in feature_importance.iterrows():
    print(f"{row['Feature']}: {row['Coefficient']:.4f}")

# === 7. SAMPLE PREDICTIONS ===
print("\n=== SAMPLE PREDICTIONS ===")

# Get a few sample patients from test set
sample_indices = [0, 1, 2] if len(X_test) >= 3 else list(range(len(X_test)))

for i in sample_indices:
    patient_data = X_test.iloc[i]
    actual = y_test.iloc[i]
    predicted = y_test_pred[i]
    probability = y_test_proba[i]
    
    print(f"\nPatient {i+1}:")
    print(f"  Actual: {'Diabetes' if actual == 1 else 'No Diabetes'}")
    print(f"  Predicted: {'Diabetes' if predicted == 1 else 'No Diabetes'}")
    print(f"  Diabetes Probability: {probability:.1%}")
    print(f"  Correct: {'✓' if actual == predicted else '✗'}")

# === 8. SAVE MODEL ===
print("\n=== SAVING MODEL ===")
try:
    # Create models directory if it doesn't exist
    import os
    os.makedirs('models', exist_ok=True)
    
    # Save the trained model
    joblib.dump(model, 'models/logistic_regression_demo.pkl')
    joblib.dump(feature_names, 'models/feature_names_demo.pkl')
    
    print("✓ Model saved as 'models/logistic_regression_demo.pkl'")
    print("✓ Feature names saved as 'models/feature_names_demo.pkl'")
    
except Exception as e:
    print(f"Error saving model: {e}")

# === 9. DEMO COMPLETE ===
print("\n=== DEMO COMPLETE ===")
print("✓ Successfully imported LogisticRegression from scikit-learn")
print("✓ Trained model on diabetes data")
print("✓ Made predictions and evaluated performance")
print("✓ Analyzed feature importance")
print("✓ Saved trained model for future use")

print(f"\nFinal Model Performance:")
print(f"- Test Accuracy: {test_accuracy:.1%}")
print(f"- Model Type: Logistic Regression")
print(f"- Features Used: {len(feature_names)}")
print(f"- Training Samples: {len(X_train)}")
print(f"- Test Samples: {len(X_test)}")
