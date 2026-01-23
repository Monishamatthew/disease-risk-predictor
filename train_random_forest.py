import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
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

def train_random_forest(X_train, y_train):
    """Train RandomForest model with hyperparameter tuning"""
    print("\n=== TRAINING RANDOM FOREST ===")
    
    # Define parameter grid for GridSearchCV
    param_grid = {
        'n_estimators': [100, 200, 300],
        'max_depth': [10, 15, 20, None],
        'min_samples_split': [2, 5, 10],
        'min_samples_leaf': [1, 2, 4],
        'max_features': ['sqrt', 'log2', None]
    }
    
    # Initialize RandomForest
    rf = RandomForestClassifier(
        random_state=42,
        class_weight='balanced',
        n_jobs=-1
    )
    
    print("Performing GridSearchCV for hyperparameter tuning...")
    
    # GridSearchCV with 5-fold cross-validation
    grid_search = GridSearchCV(
        estimator=rf,
        param_grid=param_grid,
        cv=5,
        scoring='accuracy',
        n_jobs=-1,
        verbose=1
    )
    
    # Fit the model
    grid_search.fit(X_train, y_train)
    
    # Get best model
    best_rf = grid_search.best_estimator_
    
    print(f"\nBest Parameters: {grid_search.best_params_}")
    print(f"Best Cross-Validation Score: {grid_search.best_score_:.4f}")
    
    return best_rf, grid_search

def train_simple_rf(X_train, y_train):
    """Train simple RandomForest without hyperparameter tuning"""
    print("\n=== TRAINING SIMPLE RANDOM FOREST ===")
    
    # Initialize RandomForest with good default parameters
    rf = RandomForestClassifier(
        n_estimators=200,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2,
        max_features='sqrt',
        random_state=42,
        class_weight='balanced',
        n_jobs=-1
    )
    
    print("Training RandomForest with default parameters...")
    print(f"Parameters:")
    print(f"- n_estimators: {rf.n_estimators}")
    print(f"- max_depth: {rf.max_depth}")
    print(f"- min_samples_split: {rf.min_samples_split}")
    print(f"- min_samples_leaf: {rf.min_samples_leaf}")
    print(f"- max_features: {rf.max_features}")
    
    # Train the model
    rf.fit(X_train, y_train)
    print("Training completed!")
    
    return rf

def evaluate_model(model, X_train, X_test, y_train, y_test, model_name="RandomForest"):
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
        
        # Train simple RandomForest (faster)
        rf_model = train_simple_rf(X_train, y_train)
        
        # Evaluate model
        metrics = evaluate_model(rf_model, X_train, X_test, y_train, y_test, "RandomForest")
        
        # Cross-validation
        cv_scores = cross_validation(rf_model, X_train, y_train)
        metrics['cv_scores'] = cv_scores
        metrics['cv_mean'] = cv_scores.mean()
        metrics['cv_std'] = cv_scores.std()
        
        # Save model
        save_model(rf_model, "RandomForest", feature_names, metrics)
        
        print(f"\n=== RANDOM FOREST TRAINING COMPLETE ===")
        print(f"Final Model Performance:")
        print(f"- Test Accuracy: {metrics['test_accuracy']:.1%}")
        print(f"- Test ROC AUC: {metrics['test_roc_auc']:.1%}")
        print(f"- Cross-Validation: {metrics['cv_mean']:.1%} (+/- {metrics['cv_std']*2:.1%})")
        
        # Compare with LogisticRegression if available
        try:
            lr_metrics = joblib.load('models/model_metrics.pkl')
            print(f"\n=== COMPARISON WITH LOGISTIC REGRESSION ===")
            print(f"Logistic Regression - Accuracy: {lr_metrics['test_accuracy']:.1%}, ROC AUC: {lr_metrics['test_roc_auc']:.1%}")
            print(f"Random Forest - Accuracy: {metrics['test_accuracy']:.1%}, ROC AUC: {metrics['test_roc_auc']:.1%}")
            
            acc_improvement = metrics['test_accuracy'] - lr_metrics['test_accuracy']
            auc_improvement = metrics['test_roc_auc'] - lr_metrics['test_roc_auc']
            
            print(f"Improvement:")
            print(f"- Accuracy: {acc_improvement:+.1%}")
            print(f"- ROC AUC: {auc_improvement:+.1%}")
            
        except FileNotFoundError:
            print("Logistic Regression model not found for comparison")
        
    except FileNotFoundError:
        print("Error: Data files not found. Please ensure data files exist in 'data/' directory")
    except Exception as e:
        print(f"Error during training: {e}")

if __name__ == "__main__":
    main()
