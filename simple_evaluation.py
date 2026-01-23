import pandas as pd
import numpy as np
import joblib
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_auc_score
)

def evaluate_model():
    """Comprehensive model evaluation"""
    print("=== COMPREHENSIVE MODEL EVALUATION ===")
    
    # Load model and data
    print("Loading model and test data...")
    model = joblib.load('models/logistic_regression_model.pkl')
    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]
    
    # Make predictions
    print("Making predictions...")
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]
    
    print(f"Test set size: {len(X_test)} samples")
    print(f"Actual positives: {y_test.sum()} ({y_test.mean():.1%})")
    print(f"Predicted positives: {y_pred.sum()} ({y_pred.mean():.1%})")
    
    # === ACCURACY ===
    print("\n=== ACCURACY METRICS ===")
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Overall Accuracy: {accuracy:.4f} ({accuracy:.1%})")
    print(f"Correct predictions: {int(accuracy * len(X_test))} / {len(X_test)}")
    
    # === PRECISION ===
    print("\n=== PRECISION METRICS ===")
    precision_macro = precision_score(y_test, y_pred, average='macro')
    precision_weighted = precision_score(y_test, y_pred, average='weighted')
    precision_binary = precision_score(y_test, y_pred, average='binary')
    precision_per_class = precision_score(y_test, y_pred, average=None)
    
    print(f"Precision (Macro): {precision_macro:.4f} ({precision_macro:.1%})")
    print(f"Precision (Weighted): {precision_weighted:.4f} ({precision_weighted:.1%})")
    print(f"Precision (Diabetes Class): {precision_binary:.4f} ({precision_binary:.1%})")
    print(f"Precision (No Diabetes): {precision_per_class[0]:.4f} ({precision_per_class[0]:.1%})")
    print(f"Precision (Diabetes): {precision_per_class[1]:.4f} ({precision_per_class[1]:.1%})")
    
    # === RECALL ===
    print("\n=== RECALL METRICS ===")
    recall_macro = recall_score(y_test, y_pred, average='macro')
    recall_weighted = recall_score(y_test, y_pred, average='weighted')
    recall_binary = recall_score(y_test, y_pred, average='binary')
    recall_per_class = recall_score(y_test, y_pred, average=None)
    
    print(f"Recall (Macro): {recall_macro:.4f} ({recall_macro:.1%})")
    print(f"Recall (Weighted): {recall_weighted:.4f} ({recall_weighted:.1%})")
    print(f"Recall (Diabetes Class): {recall_binary:.4f} ({recall_binary:.1%})")
    print(f"Recall (No Diabetes): {recall_per_class[0]:.4f} ({recall_per_class[0]:.1%})")
    print(f"Recall (Diabetes): {recall_per_class[1]:.4f} ({recall_per_class[1]:.1%})")
    
    # === F1-SCORE ===
    print("\n=== F1-SCORE METRICS ===")
    f1_macro = f1_score(y_test, y_pred, average='macro')
    f1_weighted = f1_score(y_test, y_pred, average='weighted')
    f1_binary = f1_score(y_test, y_pred, average='binary')
    f1_per_class = f1_score(y_test, y_pred, average=None)
    
    print(f"F1-Score (Macro): {f1_macro:.4f} ({f1_macro:.1%})")
    print(f"F1-Score (Weighted): {f1_weighted:.4f} ({f1_weighted:.1%})")
    print(f"F1-Score (Diabetes Class): {f1_binary:.4f} ({f1_binary:.1%})")
    print(f"F1-Score (No Diabetes): {f1_per_class[0]:.4f} ({f1_per_class[0]:.1%})")
    print(f"F1-Score (Diabetes): {f1_per_class[1]:.4f} ({f1_per_class[1]:.1%})")
    
    # === ROC AUC ===
    print("\n=== ROC AUC ===")
    roc_auc = roc_auc_score(y_test, y_proba)
    print(f"ROC AUC Score: {roc_auc:.4f} ({roc_auc:.1%})")
    
    # === CONFUSION MATRIX ===
    print("\n=== CONFUSION MATRIX ===")
    cm = confusion_matrix(y_test, y_pred)
    tn, fp, fn, tp = cm.ravel()
    
    print("Confusion Matrix:")
    print("              Predicted")
    print("              No Diabetes  Diabetes")
    print("Actual No Diabetes    ", tn, "        ", fp)
    print("Actual Diabetes       ", fn, "        ", tp)
    
    print(f"\nConfusion Matrix Analysis:")
    print(f"True Negatives (TN): {tn} - Correctly predicted No Diabetes")
    print(f"False Positives (FP): {fp} - Incorrectly predicted Diabetes")
    print(f"False Negatives (FN): {fn} - Incorrectly predicted No Diabetes")
    print(f"True Positives (TP): {tp} - Correctly predicted Diabetes")
    
    # Derived metrics from confusion matrix
    sensitivity = tp / (tp + fn) if (tp + fn) > 0 else 0
    specificity = tn / (tn + fp) if (tn + fp) > 0 else 0
    precision_pos = tp / (tp + fp) if (tp + fp) > 0 else 0
    precision_neg = tn / (tn + fn) if (tn + fn) > 0 else 0
    fpr = fp / (fp + tn) if (fp + tn) > 0 else 0
    fnr = fn / (fn + tp) if (fn + tp) > 0 else 0
    
    print(f"\nDerived Metrics:")
    print(f"Sensitivity (True Positive Rate): {sensitivity:.4f} ({sensitivity:.1%})")
    print(f"Specificity (True Negative Rate): {specificity:.4f} ({specificity:.1%})")
    print(f"Precision (Positive): {precision_pos:.4f} ({precision_pos:.1%})")
    print(f"Precision (Negative): {precision_neg:.4f} ({precision_neg:.1%})")
    print(f"False Positive Rate: {fpr:.4f} ({fpr:.1%})")
    print(f"False Negative Rate: {fnr:.4f} ({fnr:.1%})")
    
    # === CLASSIFICATION REPORT ===
    print("\n=== DETAILED CLASSIFICATION REPORT ===")
    report = classification_report(y_test, y_pred, target_names=['No Diabetes', 'Diabetes'])
    print(report)
    
    # === THRESHOLD ANALYSIS ===
    print("\n=== THRESHOLD ANALYSIS ===")
    thresholds = [0.3, 0.4, 0.5, 0.6, 0.7]
    
    print("Threshold | Accuracy | Precision | Recall | F1-Score")
    print("-" * 50)
    
    for threshold in thresholds:
        y_pred_thresh = (y_proba >= threshold).astype(int)
        
        acc = accuracy_score(y_test, y_pred_thresh)
        prec = precision_score(y_test, y_pred_thresh, zero_division=0)
        rec = recall_score(y_test, y_pred_thresh, zero_division=0)
        f1 = f1_score(y_test, y_pred_thresh, zero_division=0)
        
        print(f"{threshold:.1f}     | {acc:.3f}    | {prec:.3f}     | {rec:.3f}  | {f1:.3f}")
    
    # === SUMMARY ===
    print("\n=== EVALUATION SUMMARY ===")
    print(f"Model Performance on Test Set ({len(X_test)} samples):")
    print(f"  Accuracy: {accuracy:.1%}")
    print(f"  Precision (Diabetes): {precision_binary:.1%}")
    print(f"  Recall (Diabetes): {recall_binary:.1%}")
    print(f"  F1-Score (Diabetes): {f1_binary:.1%}")
    print(f"  ROC AUC: {roc_auc:.1%}")
    print(f"  Sensitivity: {sensitivity:.1%}")
    print(f"  Specificity: {specificity:.1%}")
    
    # Save results
    results = {
        'accuracy': accuracy,
        'precision_macro': precision_macro,
        'precision_binary': precision_binary,
        'recall_macro': recall_macro,
        'recall_binary': recall_binary,
        'f1_macro': f1_macro,
        'f1_binary': f1_binary,
        'roc_auc': roc_auc,
        'sensitivity': sensitivity,
        'specificity': specificity,
        'true_negatives': tn,
        'false_positives': fp,
        'false_negatives': fn,
        'true_positives': tp
    }
    
    results_df = pd.DataFrame([results])
    results_df.to_csv('model_evaluation_results.csv', index=False)
    print(f"\nResults saved to: model_evaluation_results.csv")
    
    return results

if __name__ == "__main__":
    try:
        results = evaluate_model()
        print(f"\nEvaluation completed successfully!")
    except FileNotFoundError:
        print("Error: Model files not found. Please train the model first using train_model.py")
    except Exception as e:
        print(f"Error during evaluation: {e}")
