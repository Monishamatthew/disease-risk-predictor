import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import cross_val_score, GridSearchCV
import joblib

def load_data():
    """Load training and test data"""
    print("Loading training and test data...")
    X_train = pd.read_csv('data/X_train.csv')
    X_test = pd.read_csv('data/X_test.csv')
    y_train = pd.read_csv('data/y_train.csv').iloc[:, 0]
    y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]
    
    print(f"Training data shape: {X_train.shape}")
    print(f"Test data shape: {X_test.shape}")
    print(f"Training target shape: {y_train.shape}")
    print(f"Test target shape: {y_test.shape}")
    
    return X_train, X_test, y_train, y_test

def train_xgboost(X_train, y_train):
    """Train XGBoost model with good parameters"""
    print("\n=== TRAINING XGBOOST ===")
    
    # Initialize XGBoost classifier with optimized parameters
    xgb_model = xgb.XGBClassifier(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        gamma=0.1,
        reg_alpha=0.1,
        reg_lambda=1.0,
        random_state=42,
        objective='binary:logistic',
        eval_metric='logloss',
        use_label_encoder=False,
        n_jobs=-1
    )
    
    print("Training XGBoost with parameters:")
    print(f"- n_estimators: {xgb_model.n_estimators}")
    print(f"- max_depth: {xgb_model.max_depth}")
    print(f"- learning_rate: {xgb_model.learning_rate}")
    print(f"- subsample: {xgb_model.subsample}")
    print(f"- colsample_bytree: {xgb_model.colsample_bytree}")
    print(f"- gamma: {xgb_model.gamma}")
    print(f"- reg_alpha: {xgb_model.reg_alpha}")
    print(f"- reg_lambda: {xgb_model.reg_lambda}")
    
    # Train the model
    xgb_model.fit(X_train, y_train)
    print("Training completed!")
    
    return xgb_model

def train_simple_xgboost(X_train, y_train):
    """Train simple XGBoost with basic parameters"""
    print("\n=== TRAINING SIMPLE XGBOOST ===")
    
    # Initialize XGBoost with basic parameters
    xgb_model = xgb.XGBClassifier(
        n_estimators=200,
        max_depth=5,
        learning_rate=0.1,
        random_state=42,
        objective='binary:logistic',
        eval_metric='logloss',
        use_label_encoder=False,
        n_jobs=-1
    )
    
    print("Training XGBoost with basic parameters...")
    
    # Train the model
    xgb_model.fit(X_train, y_train)
    print("Training completed!")
    
    return xgb_model

def evaluate_model(model, X_train, X_test, y_train, y_test, model_name="XGBoost"):
    """Evaluate model performance"""
    print(f"\n=== {model_name} EVALUATION ===")
    
    # Make predictions
    y_train_pred = model.predict(X_train)
    y_train_proba = model.predict_proba(X_train)[:, 1]
    
    y_test_pred = model.predict(X_test)
    y_test_proba = model.predict_proba(X_test)[:, 1]
    
    # Training set performance
    train_accuracy = accuracy_score(y_train, y_train_pred)
    train_roc_auc = roc_auc_score(y_train, y_train_proba)
    
    print(f"Training Set Performance:")
    print(f"Accuracy: {train_accuracy:.4f} ({train_accuracy:.1%})")
    print(f"ROC AUC: {train_roc_auc:.4f} ({train_roc_auc:.1%})")
    
    # Test set performance
    test_accuracy = accuracy_score(y_test, y_test_pred)
    test_roc_auc = roc_auc_score(y_test, y_test_proba)
    
    print(f"\nTest Set Performance:")
    print(f"Accuracy: {test_accuracy:.4f} ({test_accuracy:.1%})")
    print(f"ROC AUC: {test_roc_auc:.4f} ({test_roc_auc:.1%})")
    
    # Detailed classification report
    print(f"\nDetailed Classification Report (Test Set):")
    print(classification_report(y_test, y_test_pred, target_names=['No Diabetes', 'Diabetes']))
    
    # Confusion Matrix
    print(f"\nConfusion Matrix (Test Set):")
    cm = confusion_matrix(y_test, y_test_pred)
    print(cm)
    
    tn, fp, fn, tp = cm.ravel()
    print(f"True Negatives: {tn}")
    print(f"False Positives: {fp}")
    print(f"False Negatives: {fn}")
    print(f"True Positives: {tp}")
    
    # Feature importance
    if hasattr(model, 'feature_importances_'):
        print(f"\nFeature Importance:")
        feature_names = X_train.columns
        importances = model.feature_importances_
        
        feature_importance = pd.DataFrame({
            'Feature': feature_names,
            'Importance': importances
        }).sort_values('Importance', ascending=False)
        
        print("Top 10 Most Important Features:")
        print(feature_importance.head(10))
    
    return {
        'train_accuracy': train_accuracy,
        'test_accuracy': test_accuracy,
        'train_roc_auc': train_roc_auc,
        'test_roc_auc': test_roc_auc,
        'confusion_matrix': cm,
        'feature_importance': feature_importance if hasattr(model, 'feature_importances_') else None
    }

def cross_validation(model, X_train, y_train):
    """Perform cross-validation"""
    print(f"\n=== CROSS-VALIDATION ===")
    
    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
    print(f"5-Fold Cross-Validation Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
    print(f"Individual CV Scores: {cv_scores}")
    
    return cv_scores

def save_model(model, model_name, feature_names, metrics):
    """Save trained model and metrics"""
    print(f"\n=== SAVING {model_name.upper()} MODEL ===")
    
    # Create models directory if it doesn't exist
    import os
    os.makedirs('models', exist_ok=True)
    
    # Save model
    model_filename = f'models/{model_name.lower().replace(" ", "_")}_model.pkl'
    joblib.dump(model, model_filename)
    print(f"Model saved as: {model_filename}")
    
    # Save feature names
    feature_filename = f'models/{model_name.lower().replace(" ", "_")}_features.pkl'
    joblib.dump(feature_names, feature_filename)
    print(f"Feature names saved as: {feature_filename}")
    
    # Save metrics
    metrics_filename = f'models/{model_name.lower().replace(" ", "_")}_metrics.pkl'
    joblib.dump(metrics, metrics_filename)
    print(f"Metrics saved as: {metrics_filename}")
    
    return model_filename, feature_filename, metrics_filename

def main():
    """Main training function"""
    try:
        # Load data
        X_train, X_test, y_train, y_test = load_data()
        feature_names = X_train.columns
        
        # Train XGBoost
        xgb_model = train_xgboost(X_train, y_train)
        
        # Evaluate model
        metrics = evaluate_model(xgb_model, X_train, X_test, y_train, y_test, "XGBoost")
        
        # Cross-validation
        cv_scores = cross_validation(xgb_model, X_train, y_train)
        metrics['cv_scores'] = cv_scores
        metrics['cv_mean'] = cv_scores.mean()
        metrics['cv_std'] = cv_scores.std()
        
        # Save model
        save_model(xgb_model, "XGBoost", feature_names, metrics)
        
        print(f"\n=== XGBOOST TRAINING COMPLETE ===")
        print(f"Final Model Performance:")
        print(f"- Test Accuracy: {metrics['test_accuracy']:.1%}")
        print(f"- Test ROC AUC: {metrics['test_roc_auc']:.1%}")
        print(f"- Cross-Validation: {metrics['cv_mean']:.1%} (+/- {metrics['cv_std']*2:.1%})")
        
        # Compare with LogisticRegression if available
        try:
            lr_metrics = joblib.load('models/model_metrics.pkl')
            print(f"\n=== COMPARISON WITH LOGISTIC REGRESSION ===")
            print(f"Logistic Regression - Accuracy: {lr_metrics['test_accuracy']:.1%}, ROC AUC: {lr_metrics['test_roc_auc']:.1%}")
            print(f"XGBoost - Accuracy: {metrics['test_accuracy']:.1%}, ROC AUC: {metrics['test_roc_auc']:.1%}")
            
            acc_improvement = metrics['test_accuracy'] - lr_metrics['test_accuracy']
            auc_improvement = metrics['test_roc_auc'] - lr_metrics['test_roc_auc']
            
            print(f"Improvement:")
            print(f"- Accuracy: {acc_improvement:+.1%}")
            print(f"- ROC AUC: {auc_improvement:+.1%}")
            
        except FileNotFoundError:
            print("Logistic Regression model not found for comparison")
        
        # Compare with RandomForest if available
        try:
            rf_metrics = joblib.load('models/randomforest_metrics.pkl')
            print(f"\n=== COMPARISON WITH RANDOM FOREST ===")
            print(f"Random Forest - Accuracy: {rf_metrics['test_accuracy']:.1%}, ROC AUC: {rf_metrics['test_roc_auc']:.1%}")
            print(f"XGBoost - Accuracy: {metrics['test_accuracy']:.1%}, ROC AUC: {metrics['test_roc_auc']:.1%}")
            
            acc_improvement = metrics['test_accuracy'] - rf_metrics['test_accuracy']
            auc_improvement = metrics['test_roc_auc'] - rf_metrics['test_roc_auc']
            
            print(f"Improvement:")
            print(f"- Accuracy: {acc_improvement:+.1%}")
            print(f"- ROC AUC: {auc_improvement:+.1%}")
            
        except FileNotFoundError:
            print("Random Forest model not found for comparison")
        
    except FileNotFoundError:
        print("Error: Data files not found. Please ensure data files exist in 'data/' directory")
    except ImportError:
        print("Error: XGBoost not installed. Please install it using: pip install xgboost")
    except Exception as e:
        print(f"Error during training: {e}")

if __name__ == "__main__":
    main()
