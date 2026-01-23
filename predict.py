import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import StandardScaler

def load_model():
    """Load the trained Logistic Regression model and feature names"""
    model = joblib.load('models/logistic_regression_model.pkl')
    feature_names = joblib.load('models/feature_names.pkl')
    return model, feature_names

def preprocess_input(data, feature_names):
    """
    Preprocess input data to match training format
    
    Args:
        data: Dictionary or DataFrame with input features
        feature_names: List of expected feature names
    
    Returns:
        DataFrame with correct feature order and preprocessing
    """
    # Convert to DataFrame if dict
    if isinstance(data, dict):
        df = pd.DataFrame([data])
    else:
        df = data.copy()
    
    # Ensure all required features are present
    for feature in feature_names:
        if feature not in df.columns:
            df[feature] = 0  # Default value for missing features
    
    # Select only required features in correct order
    df = df[feature_names]
    
    return df

def predict_diabetes_risk(input_data):
    """
    Predict diabetes risk using trained Logistic Regression model
    
    Args:
        input_data: Dictionary with patient features
    
    Returns:
        Dictionary with prediction results
    """
    # Load model and feature names
    model, feature_names = load_model()
    
    # Preprocess input
    processed_data = preprocess_input(input_data, feature_names)
    
    # Make prediction
    prediction = model.predict(processed_data)[0]
    probability = model.predict_proba(processed_data)[0]
    
    # Get feature importance for this prediction
    coefficients = model.coef_[0]
    feature_contributions = {}
    
    for i, feature in enumerate(feature_names):
        if feature in processed_data.columns:
            contribution = coefficients[i] * processed_data[feature].iloc[0]
            feature_contributions[feature] = contribution
    
    # Sort features by contribution magnitude
    top_features = sorted(feature_contributions.items(), 
                          key=lambda x: abs(x[1]), reverse=True)[:5]
    
    results = {
        'prediction': int(prediction),
        'probability_no_diabetes': float(probability[0]),
        'probability_diabetes': float(probability[1]),
        'risk_percentage': float(probability[1] * 100),
        'risk_level': 'High' if probability[1] > 0.7 else 'Medium' if probability[1] > 0.3 else 'Low',
        'top_risk_factors': top_features
    }
    
    return results

def batch_predict(input_data_list):
    """
    Make predictions for multiple patients
    
    Args:
        input_data_list: List of dictionaries with patient features
    
    Returns:
        List of prediction results
    """
    results = []
    for data in input_data_list:
        result = predict_diabetes_risk(data)
        results.append(result)
    
    return results

# Example usage
if __name__ == "__main__":
    # Example patient data
    example_patient = {
        'age': 45,
        'bmi': 28.5,
        'blood_pressure': 140,
        'glucose': 126,
        'insulin': 150,
        'skin_thickness': 35,
        'pregnancies': 2,
        'diabetes_pedigree': 0.627
    }
    
    try:
        # Make prediction
        result = predict_diabetes_risk(example_patient)
        
        print("=== DIABETES RISK PREDICTION ===")
        print(f"Prediction: {'Diabetes' if result['prediction'] == 1 else 'No Diabetes'}")
        print(f"Risk Level: {result['risk_level']}")
        print(f"Diabetes Probability: {result['probability_diabetes']:.1%}")
        print(f"No Diabetes Probability: {result['probability_no_diabetes']:.1%}")
        
        print("\nTop Risk Factors:")
        for feature, contribution in result['top_risk_factors']:
            print(f"{feature}: {contribution:.4f}")
            
    except FileNotFoundError:
        print("Error: Model files not found. Please train the model first using train_model.py")
    except Exception as e:
        print(f"Error making prediction: {e}")
