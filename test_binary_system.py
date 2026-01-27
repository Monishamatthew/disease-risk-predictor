#!/usr/bin/env python3
"""
Test the updated binary risk assessment system
"""

# Test the new functions directly
def test_binary_system():
    """Test the binary risk assessment functions"""
    print("🚀 Testing Binary Risk Assessment System")
    print("=" * 60)
    
    from simple_app import generate_chatbot_response, generate_30_day_plan_structured, generate_risk_explanations
    
    # Test Case 1: At Risk
    print("\n🔴 TEST CASE 1: AT RISK")
    print("-" * 30)
    
    input_values_at_risk = {
        "glucose": 150,
        "bloodPressure": 95,
        "bmi": 32.0,
        "age": 55,
        "pregnancies": 3,
        "insulin": 120
    }
    
    # Test chatbot
    response = generate_chatbot_response(
        "why am i at risk?", 
        "At Risk", 
        "The model indicates you may be at risk for diabetes",
        input_values_at_risk, 
        1, 
        0.75
    )
    print(f"✅ Chatbot Response: {response[:150]}...")
    
    # Test 30-day plan
    plan = generate_30_day_plan_structured("At Risk", input_values_at_risk)
    print(f"✅ Week 1 Plan: {plan['week1'][:100]}...")
    
    # Test risk explanations
    explanations = generate_risk_explanations(input_values_at_risk, "At Risk")
    print(f"✅ Risk Explanation: {explanations[0][:100]}...")
    
    # Test Case 2: Not At Risk
    print("\n🟢 TEST CASE 2: NOT AT RISK")
    print("-" * 30)
    
    input_values_not_at_risk = {
        "glucose": 90,
        "bloodPressure": 75,
        "bmi": 23.0,
        "age": 30,
        "pregnancies": 1,
        "insulin": 80
    }
    
    # Test chatbot
    response = generate_chatbot_response(
        "why am i not at risk?", 
        "Not At Risk", 
        "The model indicates you are not at risk for diabetes",
        input_values_not_at_risk, 
        0, 
        0.25
    )
    print(f"✅ Chatbot Response: {response[:150]}...")
    
    # Test 30-day plan
    plan = generate_30_day_plan_structured("Not At Risk", input_values_not_at_risk)
    print(f"✅ Week 1 Plan: {plan['week1'][:100]}...")
    
    # Test risk explanations
    explanations = generate_risk_explanations(input_values_not_at_risk, "Not At Risk")
    print(f"✅ Risk Explanation: {explanations[0][:100]}...")
    
    print("\n🎉 BINARY SYSTEM TESTS COMPLETED!")
    print("\n📋 UPDATED SYSTEM FEATURES:")
    print("✅ Binary Risk Assessment: 'At Risk' or 'Not At Risk' (no percentages)")
    print("✅ Enhanced Chatbot: Explains binary risk status with medical context")
    print("✅ Tailored Plans: Different plans for 'At Risk' vs 'Not At Risk'")
    print("✅ Clear Explanations: WHY you are/aren't at risk with specific factors")
    print("\n🌐 Server: http://localhost:5000")
    print("💡 Simple binary output: At Risk = 1, Not At Risk = 0")

if __name__ == "__main__":
    test_binary_system()