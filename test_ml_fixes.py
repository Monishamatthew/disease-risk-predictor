#!/usr/bin/env python3
"""
TASK 7: VALIDATION TEST (MANDATORY)
Test the fixed ML pipeline with specific test cases
"""

import requests
import json

def test_prediction_endpoint():
    """Test the /predict endpoint with mandatory test cases"""
    
    print("🧪 TESTING FIXED ML PIPELINE")
    print("=" * 50)
    
    # Test Case A (Low Risk)
    print("\n📊 TEST CASE A (Expected: Low Risk)")
    test_case_a = {
        "pregnancies": 0,
        "glucose": 90,
        "bloodPressure": 110,
        "skinThickness": 20,
        "insulin": 80,
        "bmi": 22,
        "diabetesPedigreeFunction": 0.3,
        "age": 25
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', 
                               json=test_case_a, 
                               headers={'Content-Type': 'application/json'})
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Response received:")
            print(f"   Risk Level: {result.get('risk_level')}")
            print(f"   Risk Percentage: {result.get('risk_percentage')}%")
            print(f"   Main Reasons: {result.get('main_reasons')}")
            
            # Validate expected Low Risk
            if result.get('risk_level') == 'Low Risk':
                print("✅ PASS: Correctly identified as Low Risk")
            else:
                print(f"❌ FAIL: Expected Low Risk, got {result.get('risk_level')}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")
    
    # Test Case B (High Risk)
    print("\n📊 TEST CASE B (Expected: High Risk)")
    test_case_b = {
        "pregnancies": 10,
        "glucose": 300,
        "bloodPressure": 190,
        "skinThickness": 50,
        "insulin": 400,
        "bmi": 10,
        "diabetesPedigreeFunction": 2.0,
        "age": 90
    }
    
    try:
        response = requests.post('http://localhost:5000/predict', 
                               json=test_case_b, 
                               headers={'Content-Type': 'application/json'})
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Response received:")
            print(f"   Risk Level: {result.get('risk_level')}")
            print(f"   Risk Percentage: {result.get('risk_percentage')}%")
            print(f"   Main Reasons: {result.get('main_reasons')}")
            
            # Validate expected High Risk
            if result.get('risk_level') == 'High Risk':
                print("✅ PASS: Correctly identified as High Risk")
            else:
                print(f"❌ FAIL: Expected High Risk, got {result.get('risk_level')}")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")

def test_chatbot_endpoint():
    """Test the chatbot with fixed responses"""
    
    print("\n💬 TESTING CHATBOT RESPONSES")
    print("=" * 50)
    
    # Test chatbot with sample prediction
    sample_prediction = {
        "risk_level": "Medium Risk",
        "risk_percentage": 55.5,
        "main_reasons": ["High glucose level"],
        "input_values": {
            "glucose": 150,
            "bloodPressure": 120,
            "bmi": 28,
            "age": 45
        }
    }
    
    test_questions = [
        "Why is my risk medium?",
        "What factor is most concerning?",
        "How can I improve my health?"
    ]
    
    for question in test_questions:
        print(f"\n🤔 Question: {question}")
        
        try:
            response = requests.post('http://localhost:5000/chat',
                                   json={
                                       "user_question": question,
                                       "latest_prediction": sample_prediction
                                   },
                                   headers={'Content-Type': 'application/json'})
            
            if response.status_code == 200:
                result = response.json()
                print(f"🤖 Response: {result.get('reply')[:100]}...")
                print("✅ PASS: Chatbot responded successfully")
            else:
                print(f"❌ HTTP Error: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Connection Error: {e}")

def test_health_plan_endpoint():
    """Test the 30-day health plan endpoint"""
    
    print("\n📅 TESTING 30-DAY HEALTH PLAN")
    print("=" * 50)
    
    test_data = {
        "risk_level": "High Risk",
        "input_values": {
            "glucose": 200,
            "bloodPressure": 150,
            "bmi": 35,
            "age": 55
        }
    }
    
    try:
        response = requests.post('http://localhost:5000/health-plan',
                               json=test_data,
                               headers={'Content-Type': 'application/json'})
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Health plan generated successfully:")
            for week, plan in result.items():
                print(f"   {week}: {plan[:50]}...")
            print("✅ PASS: Health plan endpoint working")
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")

if __name__ == "__main__":
    print("🚀 STARTING ML PIPELINE VALIDATION TESTS")
    print("Make sure the Flask app is running on http://localhost:5000")
    print("=" * 60)
    
    # Run all tests
    test_prediction_endpoint()
    test_chatbot_endpoint()
    test_health_plan_endpoint()
    
    print("\n" + "=" * 60)
    print("🏁 TESTING COMPLETE")
    print("Check results above for any failures that need fixing")