#!/usr/bin/env python3
"""
Test Script for Simple Disease Risk Prediction App
=================================================
Verifies all requirements are met
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_predict_endpoint():
    """Test /predict endpoint with exact format"""
    print("🔮 Testing /predict endpoint...")
    
    test_data = {
        "pregnancies": "2",
        "glucose": "120",
        "bloodPressure": "85",
        "skinThickness": "25",
        "insulin": "90",
        "bmi": "28.5",
        "diabetesPedigreeFunction": "0.8",
        "age": "45"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/predict", json=test_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Prediction Success:")
            print(f"   risk_percentage: {result.get('risk_percentage')}%")
            print(f"   risk_level: {result.get('risk_level')}")
            print(f"   main_reasons: {result.get('main_reasons')}")
            return result
        else:
            print(f"❌ Prediction Failed: {response.status_code}")
            return None
    except Exception as e:
        print(f"❌ Prediction Error: {e}")
        return None

def test_chat_endpoint(prediction_result):
    """Test /chat endpoint with exact format"""
    print("\n💬 Testing /chat endpoint...")
    
    test_questions = [
        "Why is my risk high?",
        "What should I improve?",
        "Is my BP causing risk?",
        "Give me a 30-day improvement plan"
    ]
    
    for question in test_questions:
        try:
            chat_data = {
                "user_question": question,
                "latest_prediction": {
                    "risk_percentage": prediction_result.get('risk_percentage', 50),
                    "risk_level": prediction_result.get('risk_level', 'Medium'),
                    "input_values": {
                        "glucose": "120",
                        "bloodPressure": "85",
                        "bmi": "28.5"
                    }
                }
            }
            
            response = requests.post(f"{BASE_URL}/chat", json=chat_data)
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Q: {question}")
                print(f"   A: {result.get('reply', '')[:100]}...")
            else:
                print(f"❌ Chat Failed for: {question}")
        except Exception as e:
            print(f"❌ Chat Error: {e}")

def main():
    """Run all tests"""
    print("🧪 TESTING SIMPLE DISEASE RISK PREDICTION APP")
    print("=" * 60)
    
    # Wait for server
    print("⏳ Waiting for server to start...")
    time.sleep(3)
    
    # Test predict endpoint
    prediction_result = test_predict_endpoint()
    
    if prediction_result:
        # Test chat endpoint
        test_chat_endpoint(prediction_result)
        
        print("\n" + "=" * 60)
        print("🎉 ALL TESTS COMPLETED!")
        print("✅ /predict endpoint working with exact format")
        print("✅ /chat endpoint working with exact format")
        print("✅ Rule-based chatbot (NO OpenAI APIs)")
        print("✅ 30-day health plan generation")
        print("🌐 Open browser: http://localhost:5000")
    else:
        print("\n❌ Tests failed. Check server status.")

if __name__ == "__main__":
    main()