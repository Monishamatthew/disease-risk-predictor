# Example: How to use the saved diabetes prediction model

import pickle
import pandas as pd

# Load the saved model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

# Load feature names
with open('model_features.pkl', 'rb') as f:
    feature_names = pickle.load(f)

# Load model metadata
with open('model_metadata.pkl', 'rb') as f:
    metadata = pickle.load(f)

def predict_diabetes_risk(patient_data):
    """Predict diabetes risk for a single patient"""
    # Convert to DataFrame
    df = pd.DataFrame([patient_data])
    
    # Ensure all required features are present
    for feature in feature_names:
        if feature not in df.columns:
            df[feature] = 0
    
    # Select features in correct order
    df = df[feature_names]
    
    # Make prediction
    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0]
    
    return {
        'prediction': int(prediction),
        'probability_diabetes': float(probability[1]),
        'risk_level': 'High' if probability[1] > 0.7 else 'Medium' if probability[1] > 0.3 else 'Low'
    }

# Example patient data
patient_data = {
    'Pregnancies': 2,
    'Glucose': 120,
    'BloodPressure': 70,
    'SkinThickness': 25,
    'Insulin': 80,
    'BMI': 30.5,
    'DiabetesPedigreeFunction': 0.4,
    'Age': 35
}

# Make prediction
result = predict_diabetes_risk(patient_data)

print("Diabetes Risk Prediction:")
print(f"Prediction: {'Diabetes' if result['prediction'] == 1 else 'No Diabetes'}")
print(f"Risk Level: {result['risk_level']}")
print(f"Diabetes Probability: {result['probability_diabetes']:.1%}")

print(f"\nModel Information:")
print(f"Type: {metadata['model_type']}")
print(f"Accuracy: {metadata['accuracy']:.1%}")
print(f"Features: {metadata['n_features']}")
