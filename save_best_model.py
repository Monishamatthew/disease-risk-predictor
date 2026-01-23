import pickle
import joblib
import pandas as pd
import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, classification_report, confusion_matrix
import os

def save_best_model_with_pickle():
    """Save the best performing model using pickle"""
    print("=== SAVING BEST MODEL WITH PICKLE ===")
    
    # Load the best model (Logistic Regression)
    print("Loading Logistic Regression model...")
    model = joblib.load('models/logistic_regression_model.pkl')
    
    # Load feature names
    feature_names = joblib.load('models/feature_names.pkl')
    
    # Load test data for final validation
    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]
    
    # Final model validation
    print("Performing final validation...")
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]
    
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Final Model Performance:")
    print(f"- Accuracy: {accuracy:.1%}")
    print(f"- Test Samples: {len(X_test)}")
    print(f"- Features: {len(feature_names)}")
    
    # Create model metadata
    model_metadata = {
        'model_type': 'Logistic Regression',
        'accuracy': accuracy,
        'features': list(feature_names),
        'n_features': len(feature_names),
        'test_samples': len(X_test),
        'target': 'Diabetes Prediction',
        'description': 'Best performing model for diabetes risk prediction',
        'training_date': pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S'),
        'performance_metrics': {
            'accuracy': float(accuracy),
            'precision': float(precision_score(y_test, y_pred)),
            'recall': float(recall_score(y_test, y_pred)),
            'f1_score': float(f1_score(y_test, y_pred)),
            'roc_auc': float(roc_auc_score(y_test, y_proba))
        },
        'feature_importance': {
            feature: float(coef) for feature, coef in zip(feature_names, model.coef_[0])
        }
    }
    
    # Save using pickle
    print("\nSaving model using pickle...")
    
    # Create models directory if it doesn't exist
    os.makedirs('models', exist_ok=True)
    
    # Save the model
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Model saved as: model.pkl")
    
    # Save metadata
    with open('model_metadata.pkl', 'wb') as f:
        pickle.dump(model_metadata, f)
    print("Metadata saved as: model_metadata.pkl")
    
    # Save feature names separately for easy access
    with open('model_features.pkl', 'wb') as f:
        pickle.dump(feature_names, f)
    print("Feature names saved as: model_features.pkl")
    
    # Create a simple prediction function to include
    def predict_diabetes_risk(patient_data):
        """
        Predict diabetes risk for a single patient
        
        Args:
            patient_data: Dictionary with patient features
        
        Returns:
            Dictionary with prediction results
        """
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
            'probability_no_diabetes': float(probability[0]),
            'probability_diabetes': float(probability[1]),
            'risk_percentage': float(probability[1] * 100),
            'risk_level': 'High' if probability[1] > 0.7 else 'Medium' if probability[1] > 0.3 else 'Low'
        }
    
    # Save the prediction function
    with open('predict_function.pkl', 'wb') as f:
        pickle.dump(predict_diabetes_risk, f)
    print("Prediction function saved as: predict_function.pkl")
    
    return model, model_metadata, predict_diabetes_risk

def test_saved_model():
    """Test the saved pickle model"""
    print("\n=== TESTING SAVED PICKLE MODEL ===")
    
    # Load the saved model
    print("Loading saved model from pickle...")
    with open('model.pkl', 'rb') as f:
        loaded_model = pickle.load(f)
    
    # Load metadata
    with open('model_metadata.pkl', 'rb') as f:
        metadata = pickle.load(f)
    
    # Load feature names
    with open('model_features.pkl', 'rb') as f:
        features = pickle.load(f)
    
    print(f"Model loaded successfully!")
    print(f"Model type: {metadata['model_type']}")
    print(f"Accuracy: {metadata['accuracy']:.1%}")
    print(f"Features: {metadata['n_features']}")
    
    # Test with sample data
    print("\nTesting with sample patient data...")
    
    # Load test data
    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]
    
    # Test first 5 samples
    sample_predictions = []
    for i in range(min(5, len(X_test))):
        patient_data = X_test.iloc[i].to_dict()
        actual = y_test.iloc[i]
        
        # Use loaded model to predict
        patient_df = pd.DataFrame([patient_data])
        patient_df = patient_df[features]  # Ensure correct order
        
        prediction = loaded_model.predict(patient_df)[0]
        probability = loaded_model.predict_proba(patient_df)[0]
        
        sample_predictions.append({
            'patient': i + 1,
            'actual': int(actual),
            'predicted': int(prediction),
            'probability_diabetes': float(probability[1]),
            'correct': actual == prediction
        })
    
    print("Sample Predictions:")
    for pred in sample_predictions:
        status = "CORRECT" if pred['correct'] else "INCORRECT"
        print(f"Patient {pred['patient']}: {pred['actual']}→{pred['predicted']} ({pred['probability_diabetes']:.1%}) {status}")
    
    # Test prediction function
    print("\nTesting prediction function...")
    with open('predict_function.pkl', 'rb') as f:
        predict_func = pickle.load(f)
    
    sample_patient = {
        'Pregnancies': 2,
        'Glucose': 120,
        'BloodPressure': 70,
        'SkinThickness': 25,
        'Insulin': 80,
        'BMI': 30.5,
        'DiabetesPedigreeFunction': 0.4,
        'Age': 35
    }
    
    result = predict_func(sample_patient)
    print(f"Sample prediction result:")
    print(f"  Prediction: {'Diabetes' if result['prediction'] == 1 else 'No Diabetes'}")
    print(f"  Risk Level: {result['risk_level']}")
    print(f"  Diabetes Probability: {result['probability_diabetes']:.1%}")
    
    return True

def create_usage_example():
    """Create a usage example file"""
    print("\n=== CREATING USAGE EXAMPLE ===")
    
    example_code = '''
# Example: How to use the saved diabetes prediction model

import pickle
import pandas as pd

# Load the saved model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

# Load feature names
with open('model_features.pkl', 'rb') as f:
    feature_names = pickle.load(f)

# Load prediction function (optional)
with open('predict_function.pkl', 'rb') as f:
    predict_diabetes_risk = pickle.load(f)

# Method 1: Manual prediction
def predict_manual(patient_data):
    """Manual prediction using loaded model"""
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

# Method 2: Using the provided function
def predict_with_function(patient_data):
    """Using the provided prediction function"""
    return predict_diabetes_risk(patient_data)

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

# Make predictions
result1 = predict_manual(patient_data)
result2 = predict_with_function(patient_data)

print("Manual Prediction:", result1)
print("Function Prediction:", result2)

# Load model metadata
with open('model_metadata.pkl', 'rb') as f:
    metadata = pickle.load(f)

print(f"Model Information:")
print(f"Type: {metadata['model_type']}")
print(f"Accuracy: {metadata['accuracy']:.1%}")
print(f"Features: {metadata['n_features']}")
'''
    
    # Save example
    with open('model_usage_example.py', 'w') as f:
        f.write(example_code)
    
    print("Usage example saved as: model_usage_example.py")

def main():
    """Main function to save and test the model"""
    try:
        # Save the best model
        model, metadata, predict_func = save_best_model_with_pickle()
        
        # Test the saved model
        test_saved_model()
        
        # Create usage example
        create_usage_example()
        
        print(f"\n=== MODEL SAVING COMPLETE ===")
        print("Files created:")
        print("  - model.pkl (main model)")
        print("  - model_metadata.pkl (model information)")
        print("  - model_features.pkl (feature names)")
        print("  - predict_function.pkl (prediction function)")
        print("  - model_usage_example.py (usage example)")
        
        print(f"\nModel Details:")
        print(f"  Type: {metadata['model_type']}")
        print(f"  Accuracy: {metadata['accuracy']:.1%}")
        print(f"  Features: {metadata['n_features']}")
        print(f"  Saved: {metadata['training_date']}")
        
        print(f"\nReady for deployment! 🚀")
        
    except Exception as e:
        print(f"Error saving model: {e}")

if __name__ == "__main__":
    main()
