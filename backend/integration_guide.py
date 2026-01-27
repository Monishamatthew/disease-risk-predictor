"""
Frontend-Backend Integration Guide
==================================
Instructions for connecting React frontend to Flask backend
"""

import json
import requests

def test_frontend_integration():
    """
    Test the complete integration between frontend and backend
    """
    print("🔗 FRONTEND-BACKEND INTEGRATION TEST")
    print("=" * 50)
    
    # Backend URL
    BACKEND_URL = "http://localhost:5000"
    
    # Sample frontend data (matches SymptomForm.jsx structure)
    frontend_data = {
        "age": "45",
        "gender": "male",
        "height": "175",
        "weight": "80",
        "bloodPressure": "130",
        "bloodSugar": "110",
        "cholesterol": "210",
        "heartRate": "75",
        "temperature": "98.6",
        "oxygenSaturation": "97",
        "smoking": "never",
        "alcohol": "occasional",
        "exercise": "moderate",
        "familyHistory": "cardiovascular",
        "symptoms": ["Fatigue"]
    }
    
    print("📤 Sending data from frontend format...")
    print(json.dumps(frontend_data, indent=2))
    
    try:
        # Send request to backend
        response = requests.post(
            f"{BACKEND_URL}/predict",
            json=frontend_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"\n📥 Backend Response (Status: {response.status_code}):")
        print(json.dumps(response.json(), indent=2))
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✅ Integration Successful!")
            print(f"🎯 Risk Level: {result['risk_level']}")
            print(f"📊 Risk Percentage: {result['risk_percentage']}%")
            print(f"⚠️ Risk Factors: {len(result['risk_factors'])}")
            print(f"💡 Recommendations: {len(result['recommendations'])}")
            return True
        else:
            print(f"❌ Integration Failed: {response.json()}")
            return False
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        return False

def generate_frontend_code():
    """
    Generate JavaScript code for frontend integration
    """
    frontend_code = '''
// Frontend Integration Code for React App
// =======================================

// API Configuration
const API_BASE_URL = 'http://localhost:5000';

// Prediction Service
export const predictDiseaseRisk = async (formData) => {
  try {
    const response = await fetch(`${API_BASE_URL}/predict`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(formData),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const result = await response.json();
    return result;
  } catch (error) {
    console.error('Prediction error:', error);
    throw error;
  }
};

// Health Check
export const checkApiHealth = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/health`);
    const result = await response.json();
    return result;
  } catch (error) {
    console.error('Health check error:', error);
    throw error;
  }
};

// Usage in React Component
/*
import { predictDiseaseRisk } from './api';

const handleSubmit = async (formData) => {
  setLoading(true);
  try {
    const result = await predictDiseaseRisk(formData);
    setResults(result);
  } catch (error) {
    setError('Prediction failed. Please try again.');
  } finally {
    setLoading(false);
  }
};
*/
'''
    
    print("\n📱 FRONTEND INTEGRATION CODE:")
    print("=" * 50)
    print(frontend_code)
    
    # Save to file
    with open('frontend_integration.js', 'w') as f:
        f.write(frontend_code)
    print("\n✅ Frontend integration code saved to 'frontend_integration.js'")

def setup_instructions():
    """
    Print setup instructions
    """
    instructions = '''
🚀 COMPLETE SETUP INSTRUCTIONS
=============================

STEP 1: BACKEND SETUP
------------------
1. Open terminal in backend folder:
   cd disease-risk-predictor/backend

2. Install dependencies:
   pip install -r requirements.txt

3. Train the model (first time only):
   python model_training.py

4. Start the backend server:
   python app.py

5. Verify backend is running:
   Open http://localhost:5000/health in browser

STEP 2: FRONTEND SETUP
-------------------
1. Open terminal in project root:
   cd disease-risk-predictor

2. Install frontend dependencies:
   npm install

3. Update frontend to use backend:
   - Copy frontend_integration.js code to your React app
   - Update SymptomForm.jsx to call predictDiseaseRisk()
   - Update RiskResults.jsx to display backend results

4. Start frontend development server:
   npm run dev

STEP 3: INTEGRATION TESTING
-------------------------
1. Test backend API:
   python test_api.py

2. Test integration:
   python integration_guide.py

3. Test complete system:
   - Fill form in frontend
   - Submit prediction
   - Verify results display

STEP 4: PRODUCTION DEPLOYMENT
----------------------------
1. Backend:
   - Use production WSGI server (Gunicorn)
   - Set up environment variables
   - Configure CORS for production domain

2. Frontend:
   - Build for production: npm run build
   - Deploy to web server
   - Update API URL to production backend

🔧 TROUBLESHOOTING
=================

Backend Issues:
- Check if model.pkl and scaler.pkl exist
- Verify all dependencies installed
- Check Flask logs for errors

Frontend Issues:
- Verify CORS is enabled in Flask
- Check API URL configuration
- Verify data format matches backend expectations

Integration Issues:
- Check network connectivity
- Verify data format consistency
- Check browser console for errors
'''
    
    print(instructions)

def main():
    """
    Main integration function
    """
    print("🔗 DISEASE RISK PREDICTION - INTEGRATION GUIDE")
    print("=" * 60)
    
    # Test integration
    success = test_frontend_integration()
    
    # Generate frontend code
    generate_frontend_code()
    
    # Print setup instructions
    setup_instructions()
    
    if success:
        print("\n🎉 INTEGRATION SUCCESSFUL!")
        print("✅ Backend API is ready for frontend integration")
        print("📱 Use the generated code to connect your React app")
    else:
        print("\n⚠️ INTEGRATION ISSUES DETECTED")
        print("❌ Please check backend server and try again")

if __name__ == "__main__":
    main()
