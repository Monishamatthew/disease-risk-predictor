"""
Test Script for Disease Risk Prediction API
============================================
Test the Flask API endpoints with sample data
"""

import requests
import json

# API base URL
BASE_URL = "http://localhost:5000"

def test_health_endpoint():
    """Test the health check endpoint"""
    print("🏥 Testing Health Endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_prediction_endpoint():
    """Test the prediction endpoint with sample data"""
    print("\n🔮 Testing Prediction Endpoint...")
    
    # Sample test data (low risk case)
    test_data = {
        "age": "25",
        "gender": "female",
        "height": "165",
        "weight": "60",
        "bloodPressure": "110",
        "bloodSugar": "85",
        "cholesterol": "180",
        "heartRate": "72",
        "temperature": "98.6",
        "oxygenSaturation": "98",
        "smoking": "never",
        "alcohol": "occasional",
        "exercise": "regular",
        "familyHistory": "none",
        "symptoms": []
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/predict",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_high_risk_case():
    """Test with a high risk case"""
    print("\n⚠️ Testing High Risk Case...")
    
    high_risk_data = {
        "age": "65",
        "gender": "male",
        "height": "175",
        "weight": "95",
        "bloodPressure": "150",
        "bloodSugar": "180",
        "cholesterol": "250",
        "heartRate": "85",
        "temperature": "99.2",
        "oxygenSaturation": "94",
        "smoking": "current",
        "alcohol": "heavy",
        "exercise": "none",
        "familyHistory": "diabetes",
        "symptoms": ["Fatigue", "Increased Thirst", "Weight Loss"]
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/predict",
            json=high_risk_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_invalid_data():
    """Test with invalid data"""
    print("\n❌ Testing Invalid Data...")
    
    invalid_data = {
        "age": "invalid_age",
        "gender": "invalid_gender",
        "height": "-100",
        "weight": "1000"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/predict",
            json=invalid_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 400  # Should return 400 for bad request
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 DISEASE RISK PREDICTION API TESTS")
    print("=" * 50)
    
    # Test all endpoints
    tests = [
        ("Health Check", test_health_endpoint),
        ("Low Risk Prediction", test_prediction_endpoint),
        ("High Risk Prediction", test_high_risk_case),
        ("Invalid Data", test_invalid_data)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        result = test_func()
        results.append((test_name, result))
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST RESULTS SUMMARY")
    print("="*60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name:25} | {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 Overall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("🎉 All tests passed! API is working correctly!")
    else:
        print("⚠️ Some tests failed. Please check the API.")

if __name__ == "__main__":
    main()
