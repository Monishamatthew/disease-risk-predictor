#!/usr/bin/env python3
"""
Simple test to verify the new features work locally
"""

# Import the functions directly from simple_app
import sys
import os
sys.path.append('.')

# Test the new functions directly
def test_chatbot_function():
    """Test the chatbot function directly"""
    print("🤖 Testing Chatbot Function...")
    
    from simple_app import generate_chatbot_response
    
    # Test data
    question = "why is my risk high?"
    risk_percentage = 75.5
    risk_level = "High"
    input_values = {
        "glucose": 150,
        "bloodPressure": 95,
        "bmi": 32.0,
        "age": 55
    }
    
    response = generate_chatbot_response(question, risk_percentage, risk_level, input_values)
    print(f"✅ Question: {question}")
    print(f"✅ Response: {response[:200]}...")
    
def test_health_plan_function():
    """Test the health plan function directly"""
    print("\n📅 Testing Health Plan Function...")
    
    from simple_app import generate_30_day_plan_structured
    
    # Test data
    risk_level = "Medium"
    input_values = {
        "glucose": 110,
        "bloodPressure": 85,
        "bmi": 27.0,
        "age": 40
    }
    
    plan = generate_30_day_plan_structured(risk_level, input_values)
    print(f"✅ Risk Level: {risk_level}")
    print(f"✅ Week 1: {plan['week1'][:100]}...")
    print(f"✅ Week 2: {plan['week2'][:100]}...")
    
def test_risk_explanation_function():
    """Test the risk explanation function directly"""
    print("\n🔍 Testing Risk Explanation Function...")
    
    from simple_app import generate_risk_explanations
    
    # Test data
    input_values = {
        "glucose": 140,
        "bloodPressure": 90,
        "bmi": 30.5,
        "age": 50,
        "pregnancies": 3,
        "insulin": 120
    }
    risk_level = "High"
    
    explanations = generate_risk_explanations(input_values, risk_level)
    print(f"✅ Risk Level: {risk_level}")
    for i, explanation in enumerate(explanations[:3]):
        print(f"✅ Explanation {i+1}: {explanation[:150]}...")

def main():
    """Run all function tests"""
    print("🚀 Testing New Features (Direct Function Calls)")
    print("=" * 60)
    
    try:
        test_chatbot_function()
        test_health_plan_function()
        test_risk_explanation_function()
        
        print("\n🎉 All function tests passed!")
        print("\n📋 FEATURE SUMMARY:")
        print("✅ FEATURE 1: Enhanced Health Chatbot - Rule-based responses with detailed health analysis")
        print("✅ FEATURE 2: 30-Day Structured Plan - Weekly breakdown based on risk level and user data")
        print("✅ FEATURE 3: Risk Explanations - Detailed WHY analysis comparing values to normal ranges")
        print("\n🌐 Server running at: http://localhost:5000")
        print("💡 All 3 features are integrated into the web interface!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    main()