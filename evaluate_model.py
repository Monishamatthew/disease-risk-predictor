import pandas as pd
import numpy as np
import joblib
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score,
    precision_recall_curve, roc_curve
)
import matplotlib.pyplot as plt
import seaborn as sns

def load_model_and_data():
    """Load trained model and test data"""
    print("=== MODEL EVALUATION ===")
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

def calculate_basic_metrics(y_true, y_pred, y_proba):
    """Calculate basic evaluation metrics"""
    print("\n=== BASIC METRICS ===")
    
    # Accuracy
    accuracy = accuracy_score(y_true, y_pred)
    print(f"Accuracy: {accuracy:.4f} ({accuracy:.1%})")
    
    # Precision (for both classes)
    precision_macro = precision_score(y_true, y_pred, average='macro')
    precision_weighted = precision_score(y_true, y_pred, average='weighted')
    precision_binary = precision_score(y_true, y_pred, average='binary')
    
    print(f"Precision (Macro): {precision_macro:.4f} ({precision_macro:.1%})")
    print(f"Precision (Weighted): {precision_weighted:.4f} ({precision_weighted:.1%})")
    print(f"Precision (Binary - Diabetes): {precision_binary:.4f} ({precision_binary:.1%})")
    
    # Recall (for both classes)
    recall_macro = recall_score(y_true, y_pred, average='macro')
    recall_weighted = recall_score(y_true, y_pred, average='weighted')
    recall_binary = recall_score(y_true, y_pred, average='binary')
    
    print(f"Recall (Macro): {recall_macro:.4f} ({recall_macro:.1%})")
    print(f"Recall (Weighted): {recall_weighted:.4f} ({recall_weighted:.1%})")
    print(f"Recall (Binary - Diabetes): {recall_binary:.4f} ({recall_binary:.1%})")
    
    # F1 Score
    f1_macro = f1_score(y_true, y_pred, average='macro')
    f1_weighted = f1_score(y_true, y_pred, average='weighted')
    f1_binary = f1_score(y_true, y_pred, average='binary')
    
    print(f"F1 Score (Macro): {f1_macro:.4f} ({f1_macro:.1%})")
    print(f"F1 Score (Weighted): {f1_weighted:.4f} ({f1_weighted:.1%})")
    print(f"F1 Score (Binary - Diabetes): {f1_binary:.4f} ({f1_binary:.1%})")
    
    # ROC AUC
    roc_auc = roc_auc_score(y_true, y_proba)
    print(f"ROC AUC: {roc_auc:.4f} ({roc_auc:.1%})")
    
    return {
        'accuracy': accuracy,
        'precision_macro': precision_macro,
        'precision_weighted': precision_weighted,
        'precision_binary': precision_binary,
        'recall_macro': recall_macro,
        'recall_weighted': recall_weighted,
        'recall_binary': recall_binary,
        'f1_macro': f1_macro,
        'f1_weighted': f1_weighted,
        'f1_binary': f1_binary,
        'roc_auc': roc_auc
    }

def detailed_confusion_matrix(y_true, y_pred):
    """Generate and analyze confusion matrix"""
    print("\n=== CONFUSION MATRIX ===")
    
    # Generate confusion matrix
    cm = confusion_matrix(y_true, y_pred)
    
    print("Confusion Matrix:")
    print("Predicted →    No Diabetes    Diabetes")
    print("Actual No Diabetes:    ", cm[0,0], "        ", cm[0,1])
    print("Actual Diabetes:       ", cm[1,0], "        ", cm[1,1])
    
    # Extract values
    tn, fp, fn, tp = cm.ravel()
    
    print(f"\nConfusion Matrix Breakdown:")
    print(f"True Negatives (TN): {tn} - Correctly predicted No Diabetes")
    print(f"False Positives (FP): {fp} - Incorrectly predicted Diabetes")
    print(f"False Negatives (FN): {fn} - Incorrectly predicted No Diabetes")
    print(f"True Positives (TP): {tp} - Correctly predicted Diabetes")
    
    # Calculate derived metrics
    total = tn + fp + fn + tp
    
    # Sensitivity (Recall for positive class)
    sensitivity = tp / (tp + fn) if (tp + fn) > 0 else 0
    print(f"\nSensitivity (Recall): {sensitivity:.4f} ({sensitivity:.1%})")
    
    # Specificity (Recall for negative class)
    specificity = tn / (tn + fp) if (tn + fp) > 0 else 0
    print(f"Specificity: {specificity:.4f} ({specificity:.1%})")
    
    # Precision for positive class
    precision_pos = tp / (tp + fp) if (tp + fp) > 0 else 0
    print(f"Precision (Positive): {precision_pos:.4f} ({precision_pos:.1%})")
    
    # Precision for negative class
    precision_neg = tn / (tn + fn) if (tn + fn) > 0 else 0
    print(f"Precision (Negative): {precision_neg:.4f} ({precision_neg:.1%})")
    
    # False Positive Rate
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0
    print(f"False Positive Rate: {fpr:.4f} ({fpr:.1%})")
    
    # False Negative Rate
    fnr = fn / (fn + tp) if (fn + tp) > 0 else 0
    print(f"False Negative Rate: {fnr:.4f} ({fnr:.1%})")
    
    return cm, {
        'tn': tn, 'fp': fp, 'fn': fn, 'tp': tp,
        'sensitivity': sensitivity, 'specificity': specificity,
        'precision_pos': precision_pos, 'precision_neg': precision_neg,
        'fpr': fpr, 'fnr': fnr
    }

def class_specific_metrics(y_true, y_pred):
    """Calculate class-specific metrics"""
    print("\n=== CLASS-SPECIFIC METRICS ===")
    
    # Generate classification report
    report = classification_report(y_true, y_pred, target_names=['No Diabetes', 'Diabetes'], output_dict=True)
    
    print("Classification Report:")
    print(classification_report(y_true, y_pred, target_names=['No Diabetes', 'Diabetes']))
    
    # Extract class-specific metrics
    no_diabetes_metrics = report['No Diabetes']
    diabetes_metrics = report['Diabetes']
    
    print(f"\nNo Diabetes (Class 0) Metrics:")
    print(f"  Precision: {no_diabetes_metrics['precision']:.4f} ({no_diabetes_metrics['precision']:.1%})")
    print(f"  Recall: {no_diabetes_metrics['recall']:.4f} ({no_diabetes_metrics['recall']:.1%})")
    print(f"  F1-Score: {no_diabetes_metrics['f1-score']:.4f} ({no_diabetes_metrics['f1-score']:.1%})")
    print(f"  Support: {int(no_diabetes_metrics['support'])} samples")
    
    print(f"\nDiabetes (Class 1) Metrics:")
    print(f"  Precision: {diabetes_metrics['precision']:.4f} ({diabetes_metrics['precision']:.1%})")
    print(f"  Recall: {diabetes_metrics['recall']:.4f} ({diabetes_metrics['recall']:.1%})")
    print(f"  F1-Score: {diabetes_metrics['f1-score']:.4f} ({diabetes_metrics['f1-score']:.1%})")
    print(f"  Support: {int(diabetes_metrics['support'])} samples")
    
    return report

def threshold_analysis(y_true, y_proba):
    """Analyze performance at different thresholds"""
    print("\n=== THRESHOLD ANALYSIS ===")
    
    thresholds = np.arange(0.1, 1.0, 0.1)
    threshold_results = []
    
    for threshold in thresholds:
        y_pred_thresh = (y_proba >= threshold).astype(int)
        
        accuracy = accuracy_score(y_true, y_pred_thresh)
        precision = precision_score(y_true, y_pred_thresh, zero_division=0)
        recall = recall_score(y_true, y_pred_thresh, zero_division=0)
        f1 = f1_score(y_true, y_pred_thresh, zero_division=0)
        
        threshold_results.append({
            'threshold': threshold,
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1': f1
        })
    
    print("Performance at Different Thresholds:")
    print("Threshold | Accuracy | Precision | Recall | F1-Score")
    print("-" * 55)
    
    for result in threshold_results:
        print(f"{result['threshold']:.1f}     | {result['accuracy']:.3f}    | {result['precision']:.3f}     | {result['recall']:.3f}  | {result['f1']:.3f}")
    
    # Find optimal threshold (max F1)
    optimal = max(threshold_results, key=lambda x: x['f1'])
    print(f"\nOptimal Threshold: {optimal['threshold']:.1f} (F1-Score: {optimal['f1']:.3f})")
    
    return threshold_results

def save_evaluation_results(metrics, cm_details, classification_report, threshold_results):
    """Save evaluation results to files"""
    print("\n=== SAVING RESULTS ===")
    
    # Save metrics summary
    metrics_df = pd.DataFrame([metrics])
    metrics_df.to_csv('evaluation_metrics.csv', index=False)
    print("Metrics saved to: evaluation_metrics.csv")
    
    # Save confusion matrix details
    cm_df = pd.DataFrame([cm_details])
    cm_df.to_csv('confusion_matrix_details.csv', index=False)
    print("Confusion matrix details saved to: confusion_matrix_details.csv")
    
    # Save threshold analysis
    threshold_df = pd.DataFrame(threshold_results)
    threshold_df.to_csv('threshold_analysis.csv', index=False)
    print("Threshold analysis saved to: threshold_analysis.csv")
    
    # Save classification report
    report_df = pd.DataFrame(classification_report).transpose()
    report_df.to_csv('classification_report.csv')
    print("Classification report saved to: classification_report.csv")

def main():
    """Main evaluation function"""
    try:
        # Load model and data
        model, X_test, y_test, feature_names = load_model_and_data()
        
        # Make predictions
        print("\nMaking predictions...")
        y_pred = model.predict(X_test)
        y_proba = model.predict_proba(X_test)[:, 1]
        
        # Calculate basic metrics
        metrics = calculate_basic_metrics(y_test, y_pred, y_proba)
        
        # Detailed confusion matrix
        cm, cm_details = detailed_confusion_matrix(y_test, y_pred)
        
        # Class-specific metrics
        report = class_specific_metrics(y_test, y_pred)
        
        # Threshold analysis
        threshold_results = threshold_analysis(y_test, y_proba)
        
        # Save results
        save_evaluation_results(metrics, cm_details, report, threshold_results)
        
        print(f"\n=== EVALUATION COMPLETE ===")
        print(f"Model Performance Summary:")
        print(f"- Accuracy: {metrics['accuracy']:.1%}")
        print(f"- Precision (Diabetes): {metrics['precision_binary']:.1%}")
        print(f"- Recall (Diabetes): {metrics['recall_binary']:.1%}")
        print(f"- F1-Score (Diabetes): {metrics['f1_binary']:.1%}")
        print(f"- ROC AUC: {metrics['roc_auc']:.1%}")
        print(f"- Sensitivity: {cm_details['sensitivity']:.1%}")
        print(f"- Specificity: {cm_details['specificity']:.1%}")
        
        print(f"\nConfusion Matrix:")
        print(f"- True Negatives: {cm_details['tn']}")
        print(f"- False Positives: {cm_details['fp']}")
        print(f"- False Negatives: {cm_details['fn']}")
        print(f"- True Positives: {cm_details['tp']}")
        
    except FileNotFoundError:
        print("Error: Model files not found. Please train the model first using train_model.py")
    except Exception as e:
        print(f"Error during evaluation: {e}")

if __name__ == "__main__":
    main()
