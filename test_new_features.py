#!/usr/bin/env python3
"""
Test script for the 3 new features added to the Disease Risk Prediction system
"""

import requests
import json

# Base URL for the Flask app
BASE_URL = "http://localhost:5000"

def test_prediction():
    """Test the basic prediction endpoint"""
    print("🧪 Testing Prediction Endpoint...")
    
    test_data = {
        "pregnancies": 2,
        "glucose": 140,
        "bloodPressure": 85,
        "skinThickness": 25,
        "insulin": 100,
        "bmi": 28.5,
        "diabetesPedigreeFunction": 0.8,
        "age": 45
    }
    
    try:
        response = requests.post(f"{BASE_URL}/predict", json=test_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Prediction successful!")
            print(f"   Risk: {result['risk_level']} ({result['risk_percentage']}%)")
            print(f"   Main reasons: {result['main_reasons']}")
            return result, test_data
        else:
            print(f"❌ Prediction failed: {response.status_code}")
            return None, None
    except Exception as e:
        print(f"❌ Prediction error: {e}")
        return None, None

def test_chatbot(prediction_result, input_values):
    """Test FEATURE 1: Health Chatbot"""
    print("\n🤖 Testing FEATURE 1: Health Chatbot...")
    
    test_questions = [
        "Why is my risk high?",
        "What factor contributed most?",
        "Is my BP causing risk?",
        "How can I improve my health?",
        "Give me advice for my condition"
    ]
    
    for question in test_questions:
        try:
            chat_data = {
                "user_question": question,
                "latest_prediction": {
                    "risk_percentage": prediction_result["risk_percentage"],
                    "risk_level": prediction_result["risk_level"],
                    "input_values": input_values
                }
            }
            
            response = requests.post(f"{BASE_URL}/chat", json=chat_data)
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Q: {question}")
                print(f"   A: {result['reply'][:100]}...")
            else:
                print(f"❌ Chat failed for '{question}': {response.status_code}")
        except Exception as e:
            print(f"❌ Chat error for '{question}': {e}")

def test_health_plan(prediction_result, input_values):
    """Test FEATURE 2: 30-Day Health Plan"""
    print("\n📅 Testing FEATURE 2: 30-Day Health Plan...")
    
    try:
        plan_data = {
            "risk_level": prediction_result["risk_level"],
            "input_values": input_values
        }
        
        response = requests.post(f"{BASE_URL}/health-plan", json=plan_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Health plan generated successfully!")
            print(f"   Week 1: {result['week1'][:80]}...")
            print(f"   Week 2: {result['week2'][:80]}...")
            print(f"   Week 3: {result['week3'][:80]}...")
            print(f"   Week 4: {result['week4'][:80]}...")
        else:
            print(f"❌ Health plan failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Health plan error: {e}")

def test_risk_explanation(input_values, risk_level):
    """Test FEATURE 3: Risk Explanation"""
    print("\n🔍 Testing FEATURE 3: Risk Explanation...")
    
    try:
        explanation_data = {
            "input_values": input_values,
            "risk_level": risk_level
        }
        
        response = requests.post(f"{BASE_URL}/risk-explanation", json=explanation_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Risk explanations generated successfully!")
            for i, explanation in enumerate(result['explanations'][:3]):  # Show first 3
                print(f"   {i+1}. {explanation[:100]}...")
        else:
            print(f"❌ Risk explanation failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Risk explanation error: {e}")

def main():
    """Run all tests"""
    print("🚀 Testing Enhanced Disease Risk Prediction System")
    print("=" * 60)
    
    # Test basic prediction first
    prediction_result, input_values = test_prediction()
    
    if prediction_result and input_values:
        # Test all 3 new features
        test_chatbot(prediction_result, input_values)
        test_health_plan(prediction_result, input_values)
        test_risk_explanation(input_values, prediction_result["risk_level"])
        
        print("\n🎉 All feature tests completed!")
        print("\n📋 SUMMARY OF NEW FEATURES:")
        print("✅ FEATURE 1: Health Chatbot - Rule-based Q&A about health results")
        print("✅ FEATURE 2: 30-Day Health Plan - Structured weekly improvement plan")
        print("✅ FEATURE 3: Risk Explanation - WHY the risk was predicted")
        print("\n🌐 Open browser: http://localhost:5000")
        print("💡 Try the enhanced UI with all 3 new features integrated!")
    else:
        print("❌ Cannot test features - prediction endpoint failed")

if __name__ == "__main__":
    main()