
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
    print("\nBatch Predictions:")
    for i, result in enumerate(batch_results):
        print(f"Patient {i+1}: {'Diabetes' if result['prediction'] == 1 else 'No Diabetes'} ({result['risk_level']} risk)")
    
    # Model information
    model_info = predictor.get_model_info()
    print("\nModel Information:")
    print(f"Model Type: {model_info['model']['type']}")
    print(f"Model Accuracy: {model_info['model']['accuracy']:.1%}")
    print(f"Scaler Type: {model_info['scaler']['type']}")
    print(f"Features: {len(model_info['model']['features'])}")
