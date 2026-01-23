import pandas as pd
import numpy as np
import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score
import matplotlib.pyplot as plt
import seaborn as sns

def load_model_and_data():
    """Load trained model and test data"""
    print("Loading model and test data...")
    
    # Load trained model
    model = joblib.load('models/logistic_regression_model.pkl')
    feature_names = joblib.load('models/feature_names.pkl')
    
    # Load test data
    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]
    
    print(f"Test data shape: {X_test.shape}")
    print(f"Test target shape: {y_test.shape}")
    print(f"Features: {list(feature_names)}")
    
    return model, X_test, y_test, feature_names

def predict_test_set(model, X_test, y_test):
    """Make predictions on the entire test set"""
    print("\nMaking predictions on test set...")
    
    # Make predictions
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_proba)
    
    print(f"Test Accuracy: {accuracy:.4f} ({accuracy:.1%})")
    print(f"ROC AUC: {roc_auc:.4f} ({roc_auc:.1%})")
    
    return y_pred, y_proba, accuracy, roc_auc

def analyze_predictions(X_test, y_test, y_pred, y_proba):
    """Detailed analysis of predictions"""
    print("\n=== DETAILED PREDICTION ANALYSIS ===")
    
    # Create results DataFrame
    results_df = X_test.copy()
    results_df['Actual'] = y_test.values
    results_df['Predicted'] = y_pred
    results_df['Probability'] = y_proba
    results_df['Correct'] = (y_test == y_pred)
    
    # Summary statistics
    total_samples = len(results_df)
    correct_predictions = results_df['Correct'].sum()
    incorrect_predictions = total_samples - correct_predictions
    
    print(f"\nPrediction Summary:")
    print(f"Total samples: {total_samples}")
    print(f"Correct predictions: {correct_predictions} ({correct_predictions/total_samples:.1%})")
    print(f"Incorrect predictions: {incorrect_predictions} ({incorrect_predictions/total_samples:.1%})")
    
    # Actual vs Predicted counts
    print(f"\nActual Distribution:")
    print(f"No Diabetes (0): {results_df['Actual'].value_counts().get(0, 0)}")
    print(f"Diabetes (1): {results_df['Actual'].value_counts().get(1, 0)}")
    
    print(f"\nPredicted Distribution:")
    print(f"No Diabetes (0): {results_df['Predicted'].value_counts().get(0, 0)}")
    print(f"Diabetes (1): {results_df['Predicted'].value_counts().get(1, 0)}")
    
    return results_df

def show_sample_predictions(results_df, num_samples=10):
    """Show detailed predictions for sample patients"""
    print(f"\n=== SAMPLE PREDICTIONS (First {num_samples} patients) ===")
    
    sample_df = results_df.head(num_samples)
    
    for idx, row in sample_df.iterrows():
        print(f"\nPatient {idx + 1}:")
        print(f"  Actual: {'Diabetes' if row['Actual'] == 1 else 'No Diabetes'}")
        print(f"  Predicted: {'Diabetes' if row['Predicted'] == 1 else 'No Diabetes'}")
        print(f"  Diabetes Probability: {row['Probability']:.1%}")
        print(f"  Correct: {'✓' if row['Correct'] else '✗'}")
        
        # Show key features
        print(f"  Key Features:")
        print(f"    Glucose: {row['Glucose']:.0f} mg/dL")
        print(f"    BMI: {row['BMI']:.1f}")
        print(f"    Age: {row['Age']:.0f} years")
        print(f"    DiabetesPedigree: {row['DiabetesPedigreeFunction']:.3f}")

def analyze_prediction_confidence(results_df):
    """Analyze prediction confidence levels"""
    print("\n=== PREDICTION CONFIDENCE ANALYSIS ===")
    
    # Create confidence categories
    results_df['Confidence'] = pd.cut(
        results_df['Probability'], 
        bins=[0, 0.3, 0.7, 1.0], 
        labels=['Low Risk', 'Medium Risk', 'High Risk']
    )
    
    confidence_stats = results_df.groupby('Confidence').agg({
        'Correct': ['count', 'sum', 'mean'],
        'Actual': 'mean',
        'Probability': ['min', 'max', 'mean']
    }).round(3)
    
    print("\nConfidence Level Analysis:")
    print(confidence_stats)
    
    # Show confidence distribution
    print(f"\nConfidence Distribution:")
    confidence_counts = results_df['Confidence'].value_counts()
    for confidence, count in confidence_counts.items():
        percentage = count / len(results_df) * 100
        print(f"{confidence}: {count} patients ({percentage:.1f}%)")

def find_misclassifications(results_df):
    """Analyze misclassified cases"""
    print("\n=== MISCLASSIFICATION ANALYSIS ===")
    
    # Separate misclassified cases
    misclassified = results_df[~results_df['Correct']]
    false_positives = misclassified[(misclassified['Actual'] == 0) & (misclassified['Predicted'] == 1)]
    false_negatives = misclassified[(misclassified['Actual'] == 1) & (misclassified['Predicted'] == 0)]
    
    print(f"\nMisclassified Cases: {len(misclassified)} ({len(misclassified)/len(results_df):.1%})")
    print(f"False Positives: {len(false_positives)} (predicted diabetes, actually no diabetes)")
    print(f"False Negatives: {len(false_negatives)} (predicted no diabetes, actually has diabetes)")
    
    # Show examples of misclassifications
    if len(false_positives) > 0:
        print(f"\nFalse Positive Examples (predicted diabetes, actually no diabetes):")
        for idx, row in false_positives.head(3).iterrows():
            print(f"  Patient {idx + 1}: Glucose={row['Glucose']:.0f}, BMI={row['BMI']:.1f}, Prob={row['Probability']:.1%}")
    
    if len(false_negatives) > 0:
        print(f"\nFalse Negative Examples (predicted no diabetes, actually has diabetes):")
        for idx, row in false_negatives.head(3).iterrows():
            print(f"  Patient {idx + 1}: Glucose={row['Glucose']:.0f}, BMI={row['BMI']:.1f}, Prob={row['Probability']:.1%}")

def save_predictions(results_df):
    """Save predictions to CSV"""
    output_file = 'test_set_predictions.csv'
    results_df.to_csv(output_file, index=False)
    print(f"\nPredictions saved to: {output_file}")

def main():
    """Main function to run test set prediction analysis"""
    try:
        # Load model and data
        model, X_test, y_test, feature_names = load_model_and_data()
        
        # Make predictions
        y_pred, y_proba, accuracy, roc_auc = predict_test_set(model, X_test, y_test)
        
        # Analyze predictions
        results_df = analyze_predictions(X_test, y_test, y_pred, y_proba)
        
        # Show sample predictions
        show_sample_predictions(results_df, num_samples=10)
        
        # Analyze confidence
        analyze_prediction_confidence(results_df)
        
        # Find misclassifications
        find_misclassifications(results_df)
        
        # Save predictions
        save_predictions(results_df)
        
        print(f"\n=== TEST SET PREDICTION COMPLETE ===")
        print(f"Model achieved {accuracy:.1%} accuracy on {len(X_test)} test samples")
        print(f"ROC AUC: {roc_auc:.1%}")
        print(f"Predictions saved to 'test_set_predictions.csv'")
        
    except FileNotFoundError:
        print("Error: Model files not found. Please train the model first using train_model.py")
    except Exception as e:
        print(f"Error during prediction: {e}")

if __name__ == "__main__":
    main()
