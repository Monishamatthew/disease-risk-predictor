#!/usr/bin/env python3
"""
Test script for Streamlit Diabetes Prediction App
"""

import sys
import os

def test_app_imports():
    """Test if all app components can be imported"""
    try:
        import streamlit as st
        import pandas as pd
        import numpy as np
        import pickle
        import plotly.graph_objects as go
        import plotly.express as px
        from sklearn.preprocessing import StandardScaler
        print("SUCCESS: All required packages imported")
        return True
    except ImportError as e:
        print(f"ERROR: Missing package - {e}")
        return False

def test_model_files():
    """Test if all required model files exist"""
    required_files = [
        'model.pkl',
        'scaler.pkl', 
        'model_metadata.pkl',
        'scaler_metadata.pkl'
    ]
    
    missing_files = []
    existing_files = []
    
    for file in required_files:
        if os.path.exists(file):
            existing_files.append(file)
            print(f"FOUND: {file}")
        else:
            missing_files.append(file)
            print(f"MISSING: {file}")
    
    if missing_files:
        print(f"ERROR: Missing {len(missing_files)} required files")
        return False
    else:
        print(f"SUCCESS: All {len(existing_files)} required files found")
        return True

def test_app_loading():
    """Test if the app can load the predictor"""
    try:
        # Import the app module
        import app
        
        # Create predictor instance
        predictor = app.DiabetesPredictor()
        
        if predictor.loaded:
            print("SUCCESS: Predictor loaded successfully")
            print(f"Model Type: {predictor.model_metadata['model_type']}")
            print(f"Model Accuracy: {predictor.model_metadata['accuracy']:.1%}")
            print(f"Features: {predictor.model_metadata['n_features']}")
            return True
        else:
            print("ERROR: Predictor failed to load")
            return False
            
    except Exception as e:
        print(f"ERROR: Failed to load app - {e}")
        return False

def test_prediction_functionality():
    """Test basic prediction functionality"""
    try:
        import app
        
        # Create predictor
        predictor = app.DiabetesPredictor()
        
        if not predictor.loaded:
            print("SKIP: Cannot test prediction without loaded model")
            return False
        
        # Test with sample data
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
        
        # Test preprocessing
        scaled_data = predictor.preprocess(sample_patient)
        if scaled_data is not None:
            print("SUCCESS: Data preprocessing works")
        else:
            print("ERROR: Data preprocessing failed")
            return False
        
        # Test prediction
        result = predictor.predict(sample_patient)
        if result is not None:
            print("SUCCESS: Prediction functionality works")
            print(f"Sample Result: {result['risk_level']} risk ({result['probability_diabetes']:.1%})")
            return True
        else:
            print("ERROR: Prediction functionality failed")
            return False
            
    except Exception as e:
        print(f"ERROR: Prediction test failed - {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("STREAMLIT DIABETES APP - SYSTEM TEST")
    print("=" * 60)
    
    tests = [
        ("Package Imports", test_app_imports),
        ("Model Files", test_model_files),
        ("App Loading", test_app_loading),
        ("Prediction Functionality", test_prediction_functionality)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n--- Testing {test_name} ---")
        result = test_func()
        results.append((test_name, result))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = 0
    failed = 0
    
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
        else:
            failed += 1
    
    print(f"\nTotal: {passed + failed} tests")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Success Rate: {passed/(passed+failed)*100:.1f}%")
    
    if failed == 0:
        print("\nALL TESTS PASSED - App is ready to run!")
        print("Run with: streamlit run app.py")
    else:
        print(f"\n{failed} tests failed - Fix issues before running app")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
