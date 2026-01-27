#!/usr/bin/env python3
"""
Test with more realistic high-risk values to understand the ML model behavior
"""

import requests
import json

def test_realistic_high_risk():
    """Test with realistic high-risk values"""
    
    print("🧪 TESTING WITH REALISTIC HIGH-RISK VALUES")
    print("=" * 50)
    
    # More realistic high-risk case
    realistic_high_risk = {
        "pregnancies": 8,
        "glucose": 180,
        "bloodPressure": 140,
        "skinThickness": 35,
        "insulin": 200,
        "bmi": 35,
        "diabetesPedigreeFunction": 1.5,
        "age": 65
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', 
                               json=realistic_high_risk, 
                               headers={'Content-Type': 'application/json'})
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Response received:")
            print(f"   Risk Level: {result.get('risk_level')}")
            print(f"   Risk Percentage: {result.get('risk_percentage')}%")
            print(f"   Main Reasons: {result.get('main_reasons')}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")

    # Test medium risk case
    print("\n📊 TESTING MEDIUM RISK CASE")
    medium_risk = {
        "pregnancies": 3,
        "glucose": 150,
        "bloodPressure": 135,
        "skinThickness": 25,
        "insulin": 150,
        "bmi": 28,
        "diabetesPedigreeFunction": 0.8,
        "age": 50
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', 
                               json=medium_risk, 
                               headers={'Content-Type': 'application/json'})
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Response received:")
            print(f"   Risk Level: {result.get('risk_level')}")
            print(f"   Risk Percentage: {result.get('risk_percentage')}%")
            print(f"   Main Reasons: {result.get('main_reasons')}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")

if __name__ == "__main__":
    test_realistic_high_risk()