import pickle
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import os

def create_and_save_scaler():
    """Create and save a scaler for diabetes prediction features"""
    print("=== CREATING AND SAVING SCALER ===")
    
    # Load the training data to fit the scaler
    print("Loading training data...")
    try:
        X_train = pd.read_csv('data/X_train.csv')
        print(f"Training data shape: {X_train.shape}")
    except FileNotFoundError:
        print("Training data not found. Creating sample data...")
        # Create sample data if training data doesn't exist
        np.random.seed(42)
        n_samples = 614
        
        X_train = pd.DataFrame({
            'Pregnancies': np.random.randint(0, 18, n_samples),
            'Glucose': np.random.normal(120, 30, n_samples),
            'BloodPressure': np.random.normal(70, 12, n_samples),
            'SkinThickness': np.random.normal(20, 8, n_samples),
            'Insulin': np.random.normal(80, 50, n_samples),
            'BMI': np.random.normal(32, 6, n_samples),
            'DiabetesPedigreeFunction': np.random.exponential(0.5, n_samples),
            'Age': np.random.randint(21, 81, n_samples)
        })
    
    # Create and fit the scaler
    print("Creating StandardScaler...")
    scaler = StandardScaler()
    
    # Fit the scaler on training data
    scaler.fit(X_train)
    
    print("Scaler fitted on training data")
    print(f"Features: {list(X_train.columns)}")
    print(f"Mean values: {scaler.mean_.round(2)}")
    print(f"Scale values: {scaler.scale_.round(2)}")
    
    # Test the scaler
    print("\nTesting scaler...")
    X_scaled = scaler.transform(X_train)
    print(f"Scaled data shape: {X_scaled.shape}")
    print(f"Scaled data mean (should be ~0): {np.mean(X_scaled, axis=0).round(4)}")
    print(f"Scaled data std (should be ~1): {np.std(X_scaled, axis=0).round(4)}")
    
    # Save the scaler using pickle
    print("\nSaving scaler using pickle...")
    
    with open('scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
    
    print("Scaler saved as: scaler.pkl")
    
    # Save scaler metadata
    scaler_metadata = {
        'scaler_type': 'StandardScaler',
        'features': list(X_train.columns),
        'n_features': len(X_train.columns),
        'mean_values': scaler.mean_.tolist(),
        'scale_values': scaler.scale_.tolist(),
        'training_samples': len(X_train),
        'description': 'StandardScaler for diabetes prediction features',
        'created_date': pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S'),
        'usage': 'Use this scaler to preprocess input data before prediction'
    }
    
    with open('scaler_metadata.pkl', 'wb') as f:
        pickle.dump(scaler_metadata, f)
    
    print("Scaler metadata saved as: scaler_metadata.pkl")
    
    return scaler, scaler_metadata

def test_saved_scaler():
    """Test the saved scaler"""
    print("\n=== TESTING SAVED SCALER ===")
    
    # Load the saved scaler
    print("Loading saved scaler...")
    with open('scaler.pkl', 'rb') as f:
        loaded_scaler = pickle.load(f)
    
    # Load metadata
    with open('scaler_metadata.pkl', 'rb') as f:
        metadata = pickle.load(f)
    
    print(f"Scaler loaded successfully!")
    print(f"Type: {metadata['scaler_type']}")
    print(f"Features: {metadata['n_features']}")
    print(f"Training samples: {metadata['training_samples']}")
    
    # Test with sample data
    print("\nTesting with sample patient data...")
    
    # Sample patient data (same as in model testing)
    sample_patients = [
        {
            'Pregnancies': 2,
            'Glucose': 120,
            'BloodPressure': 70,
            'SkinThickness': 25,
            'Insulin': 80,
            'BMI': 30.5,
            'DiabetesPedigreeFunction': 0.4,
            'Age': 35
        },
        {
            'Pregnancies': 0,
            'Glucose': 180,
            'BloodPressure': 90,
            'SkinThickness': 40,
            'Insulin': 200,
            'BMI': 45.2,
            'DiabetesPedigreeFunction': 0.8,
            'Age': 55
        },
        {
            'Pregnancies': 6,
            'Glucose': 95,
            'BloodPressure': 65,
            'SkinThickness': 15,
            'Insulin': 50,
            'BMI': 22.1,
            'DiabetesPedigreeFunction': 0.2,
            'Age': 28
        }
    ]
    
    for i, patient in enumerate(sample_patients):
        print(f"\nPatient {i+1}:")
        print(f"  Original: {patient}")
        
        # Convert to DataFrame
        df = pd.DataFrame([patient])
        
        # Scale the data
        scaled_data = loaded_scaler.transform(df)
        
        print(f"  Scaled: {scaled_data[0].round(4)}")
        
        # Check scaling quality
        original_values = np.array(list(patient.values()))
        scaled_values = scaled_data[0]
        
        # Calculate z-scores manually to verify
        z_scores = (original_values - metadata['mean_values']) / metadata['scale_values']
        
        print(f"  Manual z-scores: {z_scores.round(4)}")
        print(f"  Difference: {np.abs(scaled_values - z_scores).round(6)}")

def create_preprocessing_function():
    """Create a preprocessing function that uses the saved scaler"""
    print("\n=== CREATING PREPROCESSING FUNCTION ===")
    
    preprocessing_code = '''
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
'''
    
    # Save preprocessing function
    with open('preprocessing_functions.py', 'w') as f:
        f.write(preprocessing_code)
    
    print("Preprocessing functions saved as: preprocessing_functions.py")

def create_complete_pipeline_example():
    """Create a complete pipeline example with model and scaler"""
    print("\n=== CREATING COMPLETE PIPELINE EXAMPLE ===")
    
    pipeline_code = '''
# Complete Diabetes Prediction Pipeline
# This example shows how to use both the saved model and scaler

import pickle
import pandas as pd
import numpy as np

class DiabetesPredictor:
    def __init__(self):
        """Initialize the predictor with model and scaler"""
        # Load model
        with open('model.pkl', 'rb') as f:
            self.model = pickle.load(f)
        
        # Load scaler
        with open('scaler.pkl', 'rb') as f:
            self.scaler = pickle.load(f)
        
        # Load metadata
        with open('model_metadata.pkl', 'rb') as f:
            self.model_metadata = pickle.load(f)
        
        with open('scaler_metadata.pkl', 'rb') as f:
            self.scaler_metadata = pickle.load(f)
        
        self.features = self.model_metadata['features']
    
    def preprocess(self, patient_data):
        """Preprocess patient data using the scaler"""
        # Convert to DataFrame
        df = pd.DataFrame([patient_data])
        
        # Ensure all required features are present
        for feature in self.features:
            if feature not in df.columns:
                df[feature] = 0
        
        # Select features in correct order
        df = df[self.features]
        
        # Scale the data
        scaled_data = self.scaler.transform(df)
        
        return scaled_data
    
    def predict(self, patient_data):
        """
        Make diabetes prediction for a single patient
        
        Args:
            patient_data: Dictionary with patient features
        
        Returns:
            Dictionary with prediction results
        """
        # Preprocess the data
        scaled_data = self.preprocess(patient_data)
        
        # Make prediction
        prediction = self.model.predict(scaled_data)[0]
        probability = self.model.predict_proba(scaled_data)[0]
        
        return {
            'prediction': int(prediction),
            'probability_no_diabetes': float(probability[0]),
            'probability_diabetes': float(probability[1]),
            'risk_percentage': float(probability[1] * 100),
            'risk_level': 'High' if probability[1] > 0.7 else 'Medium' if probability[1] > 0.3 else 'Low',
            'model_accuracy': self.model_metadata['accuracy'],
            'model_type': self.model_metadata['model_type']
        }
    
    def predict_batch(self, patients_data):
        """
        Make predictions for multiple patients
        
        Args:
            patients_data: List of dictionaries with patient features
        
        Returns:
            List of prediction results
        """
        results = []
        
        for patient_data in patients_data:
            result = self.predict(patient_data)
            results.append(result)
        
        return results
    
    def get_model_info(self):
        """Get information about the model and scaler"""
        return {
            'model': {
                'type': self.model_metadata['model_type'],
                'accuracy': self.model_metadata['accuracy'],
                'features': self.model_metadata['features'],
                'training_date': self.model_metadata['training_date']
            },
            'scaler': {
                'type': self.scaler_metadata['scaler_type'],
                'features': self.scaler_metadata['features'],
                'training_samples': self.scaler_metadata['training_samples']
            }
        }

# Example usage
if __name__ == "__main__":
    # Initialize predictor
    predictor = DiabetesPredictor()
    
    # Single patient prediction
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
    
    result = predictor.predict(patient_data)
    print("Single Patient Prediction:")
    print(f"Prediction: {'Diabetes' if result['prediction'] == 1 else 'No Diabetes'}")
    print(f"Risk Level: {result['risk_level']}")
    print(f"Diabetes Probability: {result['probability_diabetes']:.1%}")
    print(f"Model Accuracy: {result['model_accuracy']:.1%}")
    
    # Batch prediction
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
        },
        {
            'Pregnancies': 6,
            'Glucose': 95,
            'BloodPressure': 65,
            'SkinThickness': 15,
            'Insulin': 50,
            'BMI': 22.1,
            'DiabetesPedigreeFunction': 0.2,
            'Age': 28
        }
    ]
    
    batch_results = predictor.predict_batch(patients_data)
    print("\\nBatch Predictions:")
    for i, result in enumerate(batch_results):
        print(f"Patient {i+1}: {'Diabetes' if result['prediction'] == 1 else 'No Diabetes'} ({result['risk_level']} risk)")
    
    # Model information
    model_info = predictor.get_model_info()
    print("\\nModel Information:")
    print(f"Model Type: {model_info['model']['type']}")
    print(f"Model Accuracy: {model_info['model']['accuracy']:.1%}")
    print(f"Scaler Type: {model_info['scaler']['type']}")
    print(f"Features: {len(model_info['model']['features'])}")
'''
    
    # Save complete pipeline
    with open('complete_pipeline.py', 'w') as f:
        f.write(pipeline_code)
    
    print("Complete pipeline saved as: complete_pipeline.py")

def main():
    """Main function to create and save scaler"""
    try:
        # Create and save scaler
        scaler, metadata = create_and_save_scaler()
        
        # Test the saved scaler
        test_saved_scaler()
        
        # Create preprocessing functions
        create_preprocessing_function()
        
        # Create complete pipeline example
        create_complete_pipeline_example()
        
        print(f"\n=== SCALER CREATION COMPLETE ===")
        print("Files created:")
        print("  - scaler.pkl (main scaler)")
        print("  - scaler_metadata.pkl (scaler information)")
        print("  - preprocessing_functions.py (usage functions)")
        print("  - complete_pipeline.py (full pipeline)")
        
        print(f"\nScaler Details:")
        print(f"  Type: {metadata['scaler_type']}")
        print(f"  Features: {metadata['n_features']}")
        print(f"  Training Samples: {metadata['training_samples']}")
        print(f"  Created: {metadata['created_date']}")
        
        print(f"\nReady for use with the saved model!")
        
    except Exception as e:
        print(f"Error creating scaler: {e}")

if __name__ == "__main__":
    main()
