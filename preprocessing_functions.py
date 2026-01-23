
import pickle
import pandas as pd
import numpy as np

def load_scaler():
    """Load the saved scaler"""
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    
    with open('scaler_metadata.pkl', 'rb') as f:
        metadata = pickle.load(f)
    
    return scaler, metadata

def preprocess_patient_data(patient_data):
    """
    Preprocess patient data using the saved scaler
    
    Args:
        patient_data: Dictionary with patient features
    
    Returns:
        numpy array: Scaled features ready for prediction
    """
    # Load scaler
    scaler, metadata = load_scaler()
    
    # Convert to DataFrame
    df = pd.DataFrame([patient_data])
    
    # Ensure all required features are present
    for feature in metadata['features']:
        if feature not in df.columns:
            df[feature] = 0
    
    # Select features in correct order
    df = df[metadata['features']]
    
    # Scale the data
    scaled_data = scaler.transform(df)
    
    return scaled_data

def preprocess_multiple_patients(patients_data):
    """
    Preprocess multiple patients' data
    
    Args:
        patients_data: List of dictionaries with patient features
    
    Returns:
        numpy array: Scaled features ready for prediction
    """
    # Load scaler
    scaler, metadata = load_scaler()
    
    # Convert to DataFrame
    df = pd.DataFrame(patients_data)
    
    # Ensure all required features are present
    for feature in metadata['features']:
        if feature not in df.columns:
            df[feature] = 0
    
    # Select features in correct order
    df = df[metadata['features']]
    
    # Scale the data
    scaled_data = scaler.transform(df)
    
    return scaled_data

def get_feature_info():
    """Get information about the features used by the scaler"""
    _, metadata = load_scaler()
    
    return {
        'features': metadata['features'],
        'n_features': metadata['n_features'],
        'mean_values': metadata['mean_values'],
        'scale_values': metadata['scale_values'],
        'description': metadata['description']
    }

# Example usage
if __name__ == "__main__":
    # Single patient preprocessing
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
    
    scaled_data = preprocess_patient_data(patient_data)
    print("Scaled patient data:", scaled_data[0])
    
    # Multiple patients preprocessing
    patients_data = [
        patient_data,
        {
            'Pregnancies': 0,
            'Glucose': 180,
            'BloodPressure': 90,
            'SkinThickness': 40,
            'Insulin': 200,
            'BMI': 45.2,
            'DiabetesPedigreeFunction': 0.8,
            'Age': 55
        }
    ]
    
    scaled_data_multi = preprocess_multiple_patients(patients_data)
    print("Scaled multiple patients data:", scaled_data_multi)
    
    # Get feature information
    feature_info = get_feature_info()
    print("Feature information:", feature_info)
