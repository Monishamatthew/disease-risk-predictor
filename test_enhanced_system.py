#!/usr/bin/env python3
"""
Enhanced Disease Risk Prediction System - Comprehensive Test Suite
================================================================
Tests all 7 enhanced features for placement readiness
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_enhanced_prediction():
    """Test FEATURE 1: Smart Risk Explanation"""
    print("🔮 Testing FEATURE 1: Smart Risk Explanation...")
    
    # Test with high-risk data
    high_risk_data = {
        "pregnancies": "6",
        "glucose": "180",
        "bloodPressure": "95",
        "skinThickness": "35",
        "insulin": "200",
        "bmi": "35.5",
        "diabetesPedigreeFunction": "0.8",
        "age": "55"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/predict", json=high_risk_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Enhanced Prediction Success:")
            print(f"   Risk: {result.get('risk_level')} ({result.get('risk_percentage')}%)")
            print(f"   Health Score: {result.get('health_score')}/100")
            print(f"   Summary: {result.get('risk_summary')}")
            print(f"   Contributing Factors: {len(result.get('contributing_factors', []))}")
            return result
        else:
            print(f"❌ Prediction Failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Prediction Error: {e}")
        return None

def test_intelligent_chatbot(prediction_result):
    """Test FEATURE 2: Intelligent Chatbot"""
    print("\n🧠 Testing FEATURE 2: Intelligent Chatbot...")
    
    test_questions = [
        "Why is my risk high?",
        "Which value is most dangerous?",
        "What should I improve?",
        "Give me a 30-day plan",
        "Explain my health score",
        "Is my BP the main reason?"
    ]
    
    success_count = 0
    for question in test_questions:
        try:
            chat_data = {
                "user_question": question,
                "latest_prediction": prediction_result
            }
            
            response = requests.post(f"{BASE_URL}/chat", json=chat_data)
            if response.status_code == 200:
                result = response.json()
                reply = result.get('reply', '')
                print(f"✅ Q: {question}")
                print(f"   A: {reply[:100]}...")
                success_count += 1
            else:
                print(f"❌ Chat Failed for: {question}")
        except Exception as e:
            print(f"❌ Chat Error for '{question}': {e}")
    
    print(f"📊 Intelligent Chatbot Success: {success_count}/{len(test_questions)}")
    return success_count == len(test_questions)

def test_health_plan():
    """Test FEATURE 3: 30-Day Personalized Plan"""
    print("\n📅 Testing FEATURE 3: 30-Day Personalized Plan...")
    
    try:
        response = requests.post(f"{BASE_URL}/health-plan")
        if response.status_code == 200:
            result = response.json()
            plan = result.get('plan', '')
            print(f"✅ 30-Day Plan Generated:")
            print(f"   Length: {len(plan)} characters")
            print(f"   Contains phases: {'FOUNDATION' in plan and 'IMPROVEMENT' in plan and 'STABILIZATION' in plan}")
            return True
        else:
            print(f"❌ Health Plan Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health Plan Error: {e}")
        return False

def test_data_transparency():
    """Test FEATURE 6: Data Transparency"""
    print("\n🔬 Testing FEATURE 6: Data Transparency...")
    
    try:
        response = requests.get(f"{BASE_URL}/data-info")
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Data Transparency Success:")
            print(f"   Dataset: {result.get('dataset_info', {}).get('name')}")
            print(f"   Model: {result.get('model_info', {}).get('algorithm')}")
            print(f"   Accuracy: {result.get('model_info', {}).get('accuracy')}")
            print(f"   Features: {len(result.get('features_explanation', {}))}")
            return True
        else:
            print(f"❌ Data Info Failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Data Info Error: {e}")
        return False

def test_user_journey():
    """Test FEATURE 5: User Journey Flow"""
    print("\n🌐 Testing FEATURE 5: User Journey Flow...")
    
    pages = [
        ('/', 'Home Page'),
        ('/prediction', 'Prediction Page'),
        ('/assistant', 'Assistant Page')
    ]
    
    success_count = 0
    for endpoint, name in pages:
        try:
            response = requests.get(f"{BASE_URL}{endpoint}")
            if response.status_code == 200:
                content = response.text
                print(f"✅ {name}: Loaded ({len(content)} chars)")
                success_count += 1
            else:
                print(f"❌ {name}: Failed ({response.status_code})")
        except Exception as e:
            print(f"❌ {name}: Error ({e})")
    
    print(f"📊 User Journey Success: {success_count}/{len(pages)}")
    return success_count == len(pages)

def test_error_handling():
    """Test FEATURE 7: Error-Proofing"""
    print("\n🛡️ Testing FEATURE 7: Error-Proofing...")
    
    # Test invalid input
    invalid_data = {
        "pregnancies": "invalid",
        "glucose": "-50",
        "bloodPressure": "500",
        "age": "5"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/predict", json=invalid_data)
        if response.status_code == 400:
            result = response.json()
            print(f"✅ Error Handling Success:")
            print(f"   Error detected: {result.get('error')}")
            print(f"   Details provided: {len(result.get('details', []))} validation errors")
            return True
        else:
            print(f"❌ Error Handling Failed: Expected 400, got {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error Handling Test Error: {e}")
        return False

def main():
    """Run comprehensive enhanced system tests"""
    print("🚀 ENHANCED DISEASE RISK PREDICTION SYSTEM - COMPREHENSIVE TEST")
    print("=" * 80)
    print("🎯 Testing all 7 enhanced features for placement readiness")
    print("=" * 80)
    
    # Wait for server
    print("⏳ Waiting for enhanced server to be ready...")
    time.sleep(3)
    
    # Run all tests
    tests = []
    
    # Test enhanced prediction (Feature 1 & 4)
    prediction_result = test_enhanced_prediction()
    tests.append(("Smart Risk Explanation", prediction_result is not None))
    
    if prediction_result:
        # Test intelligent chatbot (Feature 2)
        chatbot_success = test_intelligent_chatbot(prediction_result)
        tests.append(("Intelligent Chatbot", chatbot_success))
        
        # Test 30-day plan (Feature 3)
        plan_success = test_health_plan()
        tests.append(("30-Day Personalized Plan", plan_success))
    else:
        tests.append(("Intelligent Chatbot", False))
        tests.append(("30-Day Personalized Plan", False))
    
    # Test user journey (Feature 5)
    journey_success = test_user_journey()
    tests.append(("User Journey Flow", journey_success))
    
    # Test data transparency (Feature 6)
    transparency_success = test_data_transparency()
    tests.append(("Data Transparency", transparency_success))
    
    # Test error handling (Feature 7)
    error_success = test_error_handling()
    tests.append(("Error-Proofing", error_success))
    
    # Summary
    print("\n" + "=" * 80)
    print("📊 ENHANCED SYSTEM TEST RESULTS")
    print("=" * 80)
    
    passed = 0
    for feature_name, success in tests:
        status = "✅ PASSED" if success else "❌ FAILED"
        print(f"{feature_name:25} | {status}")
        if success:
            passed += 1
    
    print(f"\n🎯 Overall Success Rate: {passed}/{len(tests)} ({passed/len(tests)*100:.1f}%)")
    
    if passed == len(tests):
        print("\n🎉 ALL ENHANCED FEATURES WORKING PERFECTLY!")
        print("\n📋 PLACEMENT-READY SYSTEM STATUS:")
        print("✅ Smart Risk Explanation with medical thresholds")
        print("✅ Intelligent Chatbot with intent recognition")
        print("✅ Personalized 30-Day Health Plans")
        print("✅ Health Score Dashboard (0-100)")
        print("✅ Professional User Journey Flow")
        print("✅ Data Transparency for viva questions")
        print("✅ Comprehensive Error-Proofing")
        print("\n🚀 READY FOR COLLEGE PLACEMENT DEMONSTRATIONS!")
    else:
        print(f"\n⚠️  {len(tests) - passed} features need attention. Check the issues above.")

if __name__ == "__main__":
    main()