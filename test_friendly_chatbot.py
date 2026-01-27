#!/usr/bin/env python3
"""
Test the improved friendly, flexible, context-aware chatbot
"""

import requests
import json

def test_chatbot_improvements():
    """Test the chatbot with natural, friendly questions"""
    
    print("🤖 TESTING IMPROVED FRIENDLY CHATBOT")
    print("=" * 60)
    
    # Sample prediction data for context
    sample_prediction = {
        "risk_level": "High Risk",
        "risk_percentage": 65.5,
        "main_reasons": ["High glucose level", "High blood pressure"],
        "input_values": {
            "glucose": 180,
            "bloodPressure": 140,
            "bmi": 28,
            "age": 45,
            "diabetesPedigreeFunction": 0.8
        }
    }
    
    # Test various natural questions
    test_questions = [
        # GREETING INTENT
        "hi",
        "hello there",
        "hey",
        
        # GENERAL_HELP INTENT  
        "what should I do?",
        "how to improve?",
        "help me",
        "what can I do about this?",
        "how do I avoid this problem?",
        
        # WHY_RISK INTENT
        "why is my risk high?",
        "what causes this?",
        "why do I have this risk?",
        
        # FACTOR_SPECIFIC INTENT
        "tell me about my glucose",
        "is my blood pressure bad?",
        "what about my BMI?",
        "my age factor",
        
        # PLAN_INTENT
        "give me a plan",
        "30 day routine",
        "what's my schedule?",
        
        # NATURAL VARIATIONS
        "I'm worried about my health",
        "this seems scary",
        "what's the most important thing to fix?",
        "should I see a doctor?",
        
        # FALLBACK TEST
        "random question that doesn't match patterns"
    ]
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{i:2d}. 🤔 Question: '{question}'")
        
        try:
            response = requests.post('http://localhost:5000/chat',
                                   json={
                                       "user_question": question,
                                       "latest_prediction": sample_prediction
                                   },
                                   headers={'Content-Type': 'application/json'})
            
            if response.status_code == 200:
                result = response.json()
                reply = result.get('reply', 'No reply')
                
                # Show first 100 characters of response
                print(f"    🤖 Response: {reply[:100]}{'...' if len(reply) > 100 else ''}")
                
                # Check if response is friendly (contains emojis or friendly words)
                friendly_indicators = ['😊', '👋', '🤔', '💪', '🌟', '👍', 'Great', 'Good', 'Excellent']
                is_friendly = any(indicator in reply for indicator in friendly_indicators)
                
                # Check if response is context-aware (mentions actual values)
                context_indicators = ['180', '140', '28', '45', 'High Risk', '65.5']
                is_context_aware = any(indicator in reply for indicator in context_indicators)
                
                print(f"    ✅ Friendly: {'Yes' if is_friendly else 'No'}")
                print(f"    ✅ Context-aware: {'Yes' if is_context_aware else 'No'}")
                
            else:
                print(f"    ❌ HTTP Error: {response.status_code}")
                
        except Exception as e:
            print(f"    ❌ Connection Error: {e}")

def test_different_risk_levels():
    """Test chatbot responses for different risk levels"""
    
    print("\n" + "=" * 60)
    print("🎯 TESTING CONTEXT AWARENESS WITH DIFFERENT RISK LEVELS")
    print("=" * 60)
    
    risk_scenarios = [
        {
            "name": "Low Risk Scenario",
            "prediction": {
                "risk_level": "Low Risk",
                "risk_percentage": 15.2,
                "main_reasons": [],
                "input_values": {
                    "glucose": 90,
                    "bloodPressure": 110,
                    "bmi": 22,
                    "age": 25
                }
            }
        },
        {
            "name": "Medium Risk Scenario", 
            "prediction": {
                "risk_level": "Medium Risk",
                "risk_percentage": 45.8,
                "main_reasons": ["High glucose level"],
                "input_values": {
                    "glucose": 150,
                    "bloodPressure": 125,
                    "bmi": 27,
                    "age": 50
                }
            }
        }
    ]
    
    test_question = "what should I do?"
    
    for scenario in risk_scenarios:
        print(f"\n📊 {scenario['name']}")
        print(f"   Risk: {scenario['prediction']['risk_level']} ({scenario['prediction']['risk_percentage']}%)")
        
        try:
            response = requests.post('http://localhost:5000/chat',
                                   json={
                                       "user_question": test_question,
                                       "latest_prediction": scenario['prediction']
                                   },
                                   headers={'Content-Type': 'application/json'})
            
            if response.status_code == 200:
                result = response.json()
                reply = result.get('reply', 'No reply')
                print(f"   🤖 Response: {reply[:150]}{'...' if len(reply) > 150 else ''}")
            else:
                print(f"   ❌ HTTP Error: {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ Connection Error: {e}")

if __name__ == "__main__":
    print("🚀 TESTING FRIENDLY CHATBOT IMPROVEMENTS")
    print("Make sure the Flask app is running on http://localhost:5000")
    print("=" * 60)
    
    test_chatbot_improvements()
    test_different_risk_levels()
    
    print("\n" + "=" * 60)
    print("🏁 CHATBOT TESTING COMPLETE")
    print("Check responses above for friendliness and context awareness")