#!/usr/bin/env python3
"""
Test edge cases and natural conversation flow with the improved chatbot
"""

import requests
import json

def test_natural_conversation():
    """Test natural conversation flow"""
    
    print("💬 TESTING NATURAL CONVERSATION FLOW")
    print("=" * 60)
    
    # Sample prediction for context
    sample_prediction = {
        "risk_level": "Medium Risk",
        "risk_percentage": 42.3,
        "main_reasons": ["High glucose level"],
        "input_values": {
            "glucose": 155,
            "bloodPressure": 125,
            "bmi": 26.5,
            "age": 38,
            "diabetesPedigreeFunction": 0.4
        }
    }
    
    # Natural conversation questions
    conversation_flow = [
        "Hi, I just got my results",
        "I'm a bit confused about this",
        "What does medium risk mean exactly?",
        "Should I be worried?",
        "My glucose is 155, is that bad?",
        "What's the first thing I should change?",
        "How quickly can I improve this?",
        "Do I need to see a doctor right away?",
        "Can you give me a simple plan?",
        "Thanks for the help!"
    ]
    
    for i, question in enumerate(conversation_flow, 1):
        print(f"\n{i:2d}. 👤 User: '{question}'")
        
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
                
                # Show response with line breaks for readability
                lines = reply.split('\n')
                print(f"    🤖 Bot: {lines[0]}")
                for line in lines[1:3]:  # Show up to 3 lines
                    if line.strip():
                        print(f"           {line}")
                if len(lines) > 3:
                    print("           ...")
                    
            else:
                print(f"    ❌ HTTP Error: {response.status_code}")
                
        except Exception as e:
            print(f"    ❌ Connection Error: {e}")

def test_edge_cases():
    """Test edge cases and unusual inputs"""
    
    print("\n" + "=" * 60)
    print("🔍 TESTING EDGE CASES")
    print("=" * 60)
    
    # Edge case prediction
    edge_case_prediction = {
        "risk_level": "Low Risk",
        "risk_percentage": 8.1,
        "main_reasons": [],
        "input_values": {
            "glucose": 85,
            "bloodPressure": 105,
            "bmi": 21.2,
            "age": 28,
            "diabetesPedigreeFunction": 0.2
        }
    }
    
    edge_cases = [
        "",  # Empty string
        "???",  # Just punctuation
        "glucose glucose glucose",  # Repeated words
        "HELP ME PLEASE!!!",  # All caps with punctuation
        "i dont understand anything",  # Lowercase, negative
        "this is completely wrong",  # Disagreement
        "what if I ignore this?",  # Hypothetical
        "my friend says this is fake",  # Third party reference
    ]
    
    for i, question in enumerate(edge_cases, 1):
        print(f"\n{i}. 🔍 Edge case: '{question}'")
        
        try:
            response = requests.post('http://localhost:5000/chat',
                                   json={
                                       "user_question": question,
                                       "latest_prediction": edge_case_prediction
                                   },
                                   headers={'Content-Type': 'application/json'})
            
            if response.status_code == 200:
                result = response.json()
                reply = result.get('reply', 'No reply')
                print(f"   🤖 Response: {reply[:80]}{'...' if len(reply) > 80 else ''}")
                
                # Check if response is appropriate
                if len(reply) > 10 and not reply.startswith("Error"):
                    print("   ✅ Handled gracefully")
                else:
                    print("   ⚠️ Minimal response")
            else:
                print(f"   ❌ HTTP Error: {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ Connection Error: {e}")

if __name__ == "__main__":
    print("🚀 TESTING CHATBOT EDGE CASES AND NATURAL FLOW")
    print("Make sure the Flask app is running on http://localhost:5000")
    
    test_natural_conversation()
    test_edge_cases()
    
    print("\n" + "=" * 60)
    print("🏁 EDGE CASE TESTING COMPLETE")
    print("Chatbot should handle natural conversation and edge cases gracefully")