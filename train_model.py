import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import cross_val_score
import joblib

# Load the preprocessed training and test data
print("Loading training and test data...")
X_train = pd.read_csv('data/X_train.csv')
X_test = pd.read_csv('data/X_test.csv')
y_train = pd.read_csv('data/y_train.csv').iloc[:, 0]  # Convert to Series
y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]   # Convert to Series

print(f"Training data shape: {X_train.shape}")
print(f"Test data shape: {X_test.shape}")
print(f"Training target shape: {y_train.shape}")
print(f"Test target shape: {y_test.shape}")

# Initialize and train Logistic Regression model
print("\nTraining Logistic Regression model...")
model = LogisticRegression(
    random_state=42,
    max_iter=1000,
    solver='liblinear',
    class_weight='balanced'  # Handle imbalanced classes
)

# Train the model
model.fit(X_train, y_train)

# Make predictions on training set
y_train_pred = model.predict(X_train)
y_train_proba = model.predict_proba(X_train)[:, 1]

# Make predictions on test set
y_test_pred = model.predict(X_test)
y_test_proba = model.predict_proba(X_test)[:, 1]

# Evaluate the model
print("\n=== MODEL EVALUATION ===")

# Training set performance
print("\nTraining Set Performance:")
train_accuracy = accuracy_score(y_train, y_train_pred)
print(f"Accuracy: {train_accuracy:.4f}")
print(f"ROC AUC: {roc_auc_score(y_train, y_train_proba):.4f}")

# Test set performance
print("\nTest Set Performance:")
test_accuracy = accuracy_score(y_test, y_test_pred)
print(f"Accuracy: {test_accuracy:.4f}")
print(f"ROC AUC: {roc_auc_score(y_test, y_test_proba):.4f}")

# Detailed classification report
print("\nDetailed Classification Report (Test Set):")
print(classification_report(y_test, y_test_pred))

# Confusion Matrix
print("\nConfusion Matrix (Test Set):")
cm = confusion_matrix(y_test, y_test_pred)
print(cm)
print(f"True Negatives: {cm[0,0]}")
print(f"False Positives: {cm[0,1]}")
print(f"False Negatives: {cm[1,0]}")
print(f"True Positives: {cm[1,1]}")

# Cross-validation
print("\nCross-Validation (5-fold):")
cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
print(f"CV Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")

# Feature importance (coefficients)
print("\nFeature Coefficients:")
feature_names = X_train.columns
coefficients = model.coef_[0]

# Create a DataFrame for better visualization
feature_importance = pd.DataFrame({
    'Feature': feature_names,
    'Coefficient': coefficients,
    'Abs_Coefficient': np.abs(coefficients)
}).sort_values('Abs_Coefficient', ascending=False)

print("Top 10 Most Important Features:")
print(feature_importance.head(10))

# Save the trained model
print("\nSaving trained model...")
joblib.dump(model, 'models/logistic_regression_model.pkl')
print("Model saved as 'models/logistic_regression_model.pkl'")

# Save feature names for later use
joblib.dump(feature_names, 'models/feature_names.pkl')
print("Feature names saved as 'models/feature_names.pkl'")

# Save model evaluation metrics
metrics = {
    'train_accuracy': train_accuracy,
    'test_accuracy': test_accuracy,
    'train_roc_auc': roc_auc_score(y_train, y_train_proba),
    'test_roc_auc': roc_auc_score(y_test, y_test_proba),
    'cv_mean': cv_scores.mean(),
    'cv_std': cv_scores.std()
}

joblib.dump(metrics, 'models/model_metrics.pkl')
print("Model metrics saved as 'models/model_metrics.pkl'")

print("\n=== TRAINING COMPLETE ===")
print(f"Model achieved {test_accuracy:.1%} accuracy on test set")
print(f"Model achieved {roc_auc_score(y_test, y_test_proba):.1%} ROC AUC on test set")
