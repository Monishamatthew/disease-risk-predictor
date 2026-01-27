#!/usr/bin/env python3
"""
Test with even more extreme values to try to get High Risk (>=70%)
"""

import requests
import json

def test_extreme_cases():
    """Test with various extreme cases to find High Risk threshold"""
    
    print("🧪 TESTING EXTREME CASES FOR HIGH RISK")
    print("=" * 50)
    
    # Test cases with increasingly extreme values
    test_cases = [
        {
            "name": "Extreme Case 1",
            "data": {
                "pregnancies": 15,
                "glucose": 400,
                "bloodPressure": 200,
                "skinThickness": 60,
                "insulin": 500,
                "bmi": 50,
                "diabetesPedigreeFunction": 3.0,
                "age": 80
            }
        },
        {
            "name": "Extreme Case 2 (Known diabetic profile)",
            "data": {
                "pregnancies": 10,
                "glucose": 250,
                "bloodPressure": 160,
                "skinThickness": 45,
                "insulin": 300,
                "bmi": 40,
                "diabetesPedigreeFunction": 2.5,
                "age": 70
            }
        },
        {
            "name": "Extreme Case 3 (Multiple risk factors)",
            "data": {
                "pregnancies": 8,
                "glucose": 200,
                "bloodPressure": 150,
                "skinThickness": 40,
                "insulin": 250,
                "bmi": 45,
                "diabetesPedigreeFunction": 2.0,
                "age": 75
            }
        }
    ]
    
    for test_case in test_cases:
        print(f"\n📊 {test_case['name']}")
        
        try:
            response = requests.post('http://localhost:5000/predict', 
                                   json=test_case['data'], 
                                   headers={'Content-Type': 'application/json'})
            
            if response.status_code == 200:
                result = response.json()
                print(f"   Risk Level: {result.get('risk_level')}")
                print(f"   Risk Percentage: {result.get('risk_percentage')}%")
                print(f"   Main Reasons: {result.get('main_reasons')}")
                
                if result.get('risk_percentage', 0) >= 70:
                    print("   ✅ HIGH RISK ACHIEVED!")
                elif result.get('risk_percentage', 0) >= 40:
                    print("   ⚠️ Medium Risk")
                else:
                    print("   ℹ️ Low Risk")
            else:
                print(f"   ❌ HTTP Error: {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ Connection Error: {e}")

if __name__ == "__main__":
    test_extreme_cases()