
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
