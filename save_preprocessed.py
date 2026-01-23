import pandas as pd
import numpy as np
import joblib
import pickle
from sklearn.preprocessing import StandardScaler
import json

print("Saving all preprocessed data for reuse...")

# Load all preprocessed components
X_train_scaled = pd.read_csv('data/X_train_scaled.csv')
X_test_scaled = pd.read_csv('data/X_test_scaled.csv')
y_train = pd.read_csv('data/y_train.csv')
y_test = pd.read_csv('data/y_test.csv')
scaler = joblib.load('data/scaler.pkl')

# Convert y to Series
y_train = y_train.iloc[:, 0]
y_test = y_test.iloc[:, 0]

# Create consolidated preprocessed dataset
X_full_scaled = pd.concat([X_train_scaled, X_test_scaled], ignore_index=True)
y_full = pd.concat([y_train, y_test], ignore_index=True)

# Combine features and target for full dataset
df_preprocessed = X_full_scaled.copy()
df_preprocessed['Outcome'] = y_full

# Save consolidated preprocessed dataset
df_preprocessed.to_csv('data/diabetes_preprocessed.csv', index=False)

# Create metadata
metadata = {
    'dataset_info': {
        'total_samples': len(df_preprocessed),
        'features': list(X_full_scaled.columns),
        'target': 'Outcome',
        'feature_count': len(X_full_scaled.columns),
        'training_samples': len(X_train_scaled),
        'test_samples': len(X_test_scaled)
    },
    'preprocessing_steps': [
        'Replaced invalid zeros with median values',
        'Split into features and target',
        'Train-test split (80:20) with stratification',
        'Feature scaling using StandardScaler'
    ],
    'class_distribution': {
        'total': {
            'no_diabetes': int((y_full == 0).sum()),
            'diabetes': int((y_full == 1).sum()),
            'prevalence_percent': float(y_full.mean() * 100)
        },
        'training': {
            'no_diabetes': int((y_train == 0).sum()),
            'diabetes': int((y_train == 1).sum()),
            'prevalence_percent': float(y_train.mean() * 100)
        },
        'test': {
            'no_diabetes': int((y_test == 0).sum()),
            'diabetes': int((y_test == 1).sum()),
            'prevalence_percent': float(y_test.mean() * 100)
        }
    },
    'scaler_info': {
        'type': 'StandardScaler',
        'feature_means': scaler.mean_.tolist(),
        'feature_scales': scaler.scale_.tolist(),
        'feature_names': X_full_scaled.columns.tolist()
    },
    'data_files': {
        'preprocessed_full': 'data/diabetes_preprocessed.csv',
        'X_train_scaled': 'data/X_train_scaled.csv',
        'X_test_scaled': 'data/X_test_scaled.csv',
        'y_train': 'data/y_train.csv',
        'y_test': 'data/y_test.csv',
        'scaler': 'data/scaler.pkl',
        'metadata': 'data/preprocessing_metadata.json'
    }
}

# Save metadata as JSON
with open('data/preprocessing_metadata.json', 'w') as f:
    json.dump(metadata, f, indent=2)

# Save all components in a single pickle file for easy loading
preprocessing_package = {
    'X_train_scaled': X_train_scaled,
    'X_test_scaled': X_test_scaled,
    'y_train': y_train,
    'y_test': y_test,
    'scaler': scaler,
    'feature_names': X_full_scaled.columns.tolist(),
    'metadata': metadata
}

with open('data/preprocessing_package.pkl', 'wb') as f:
    pickle.dump(preprocessing_package, f)

# Create a simple loader utility
loader_code = '''
import pandas as pd
import pickle
import joblib

def load_preprocessed_data():
    """Load all preprocessed data components"""
    with open('data/preprocessing_package.pkl', 'rb') as f:
        data = pickle.load(f)
    return data

def load_metadata():
    """Load preprocessing metadata"""
    import json
    with open('data/preprocessing_metadata.json', 'r') as f:
        return json.load(f)

def get_train_test_data():
    """Quick access to train/test splits"""
    data = load_preprocessed_data()
    return (data['X_train_scaled'], data['X_test_scaled'], 
            data['y_train'], data['y_test'])

def get_scaler():
    """Load the fitted scaler"""
    return joblib.load('data/scaler.pkl')
'''

with open('data_loader.py', 'w') as f:
    f.write(loader_code)

print("Preprocessed data saved successfully!")
print("\nFiles created:")
print("  • diabetes_preprocessed.csv - Complete preprocessed dataset")
print("  • preprocessing_package.pkl - All components in one file")
print("  • preprocessing_metadata.json - Dataset information")
print("  • data_loader.py - Utility functions for loading")

print(f"\nDataset summary:")
print(f"  • Total samples: {metadata['dataset_info']['total_samples']}")
print(f"  • Features: {metadata['dataset_info']['feature_count']}")
print(f"  • Training samples: {metadata['dataset_info']['training_samples']}")
print(f"  • Test samples: {metadata['dataset_info']['test_samples']}")
print(f"  • Diabetes prevalence: {metadata['class_distribution']['total']['prevalence_percent']:.1f}%")

print("\nUsage example:")
print("  from data_loader import get_train_test_data")
print("  X_train, X_test, y_train, y_test = get_train_test_data()")
