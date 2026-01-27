#!/usr/bin/env python3
"""
Retrain the ML model properly to ensure correct predictions
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

def retrain_model():
    """Retrain the model with proper validation"""
    
    print("🔄 RETRAINING ML MODEL")
    print("=" * 40)
    
    # Load the dataset
    df = pd.read_csv('data/diabetes.csv')
    print(f"✅ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    print(f"📊 Target distribution: {df['Outcome'].value_counts().to_dict()}")
    
    # Features and target
    feature_columns = [col for col in df.columns if col != 'Outcome']
    X = df[feature_columns]
    y = df['Outcome']
    
    print(f"📋 Features: {feature_columns}")
    
    # Handle missing values (replace 0s with median for certain columns)
    columns_to_fix = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
    for col in columns_to_fix:
        if col in X.columns:
            median_val = X[col].replace(0, np.nan).median()
            X[col] = X[col].replace(0, median_val)
            print(f"   Fixed {col}: replaced 0s with median {median_val:.1f}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    print(f"✅ Data split: {X_train.shape[0]} train, {X_test.shape[0]} test")
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    print("✅ Features scaled")
    
    # Train model
    model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
    model.fit(X_train_scaled, y_train)
    print("✅ Model trained")
    
    # Evaluate model
    y_pred = model.predict(X_test_scaled)
    y_pred_proba = model.predict_proba(X_test_scaled)
    
    accuracy = accuracy_score(y_test, y_pred)
    print(f"✅ Model accuracy: {accuracy:.2%}")
    
    # Check probability distribution
    proba_class_1 = y_pred_proba[:, 1]
    print(f"📊 Probability stats for class 1 (diabetes):")
    print(f"   Min: {proba_class_1.min():.3f}")
    print(f"   Max: {proba_class_1.max():.3f}")
    print(f"   Mean: {proba_class_1.mean():.3f}")
    print(f"   Median: {np.median(proba_class_1):.3f}")
    
    # Test with extreme values
    print("\n🧪 TESTING WITH EXTREME VALUES")
    extreme_case = np.array([[10, 300, 190, 50, 400, 10, 2.0, 90]])  # Very high risk
    extreme_scaled = scaler.transform(extreme_case)
    extreme_proba = model.predict_proba(extreme_scaled)[0][1]
    print(f"   Extreme case probability: {extreme_proba:.3f} ({extreme_proba*100:.1f}%)")
    
    # Test with normal values
    normal_case = np.array([[0, 90, 110, 20, 80, 22, 0.3, 25]])  # Low risk
    normal_scaled = scaler.transform(normal_case)
    normal_proba = model.predict_proba(normal_scaled)[0][1]
    print(f"   Normal case probability: {normal_proba:.3f} ({normal_proba*100:.1f}%)")
    
    # Save model and scaler
    joblib.dump(model, 'model.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    print("✅ Model and scaler saved")
    
    return model, scaler

if __name__ == "__main__":
    retrain_model()