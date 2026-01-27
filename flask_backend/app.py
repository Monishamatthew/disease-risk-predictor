"""
Disease Risk Predictor - Flask Backend
=======================================
ML-based diabetes prediction + Rule-based health score + Chatbot
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import pandas as pd
import requests
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Global variables
model = None
scaler = None

def load_ml_model():
    """Load ML model and scaler"""
    global model, scaler
    try:
        model = pickle.load(open('../model.pkl', 'rb'))
        scaler = pickle.load(open('../scaler.pkl', 'rb'))
        print("✅ ML model and scaler loaded successfully")
        return True
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return False

# ========================================
# ML-BASED DIABETES PREDICTION
# ========================================

@app.route('/predict/diabetes', methods=['POST'])
def predict_diabetes():
    """
    ML-based diabetes prediction using trained model
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = [
            'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness',
            'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'
        ]
        
        # Check for missing fields
        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields:
            return jsonify({
                'error': f'Missing required fields: {", ".join(missing_fields)}'
            }), 400
        
        # Validate numeric and non-negative
        for field in required_fields:
            try:
                value = float(data[field])
                if value < 0:
                    return jsonify({
                        'error': f'{field} must be non-negative'
                    }), 400
                data[field] = value
            except (ValueError, TypeError):
                return jsonify({
                    'error': f'{field} must be a valid number'
                }), 400
        
        # Load model if not loaded
        if model is None or scaler is None:
            if not load_ml_model():
                return jsonify({
                    'error': 'ML model unavailable'
                }), 500
        
        # Prepare input data
        input_data = np.array([[
            data['Pregnancies'], data['Glucose'], data['BloodPressure'],
            data['SkinThickness'], data['Insulin'], data['BMI'],
            data['DiabetesPedigreeFunction'], data['Age']
        ]])
        
        # Scale the input
        scaled_input = scaler.transform(input_data)
        
        # Get prediction probabilities
        probabilities = model.predict_proba(scaled_input)[0]
        diabetes_probability = probabilities[1]  # Probability of diabetes
        
        # Classify risk level
        if diabetes_probability <= 0.3:
            risk_level = "Low"
        elif diabetes_probability <= 0.7:
            risk_level = "Medium"
        else:
            risk_level = "High"
        
        return jsonify({
            'probability': round(diabetes_probability, 3),
            'risk_level': risk_level,
            'confidence': round(max(probabilities), 3)
        })
        
    except Exception as e:
        print(f"Error in diabetes prediction: {e}")
        return jsonify({
            'error': 'Prediction service temporarily unavailable'
        }), 500

# ========================================
# RULE-BASED HEALTH SCORE
# ========================================

@app.route('/predict/health-score', methods=['POST'])
def predict_health_score():
    """
    Rule-based health score calculation
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['Age', 'BMI', 'FamilyHistory', 'Smoking', 'Alcohol']
        
        for field in required_fields:
            if field not in data:
                return jsonify({
                    'error': f'Missing required field: {field}'
                }), 400
        
        # Validate numeric fields
        try:
            age = float(data['Age'])
            bmi = float(data['BMI'])
            
            if age < 0 or bmi < 0:
                return jsonify({
                    'error': 'Age and BMI must be non-negative'
                }), 400
        except (ValueError, TypeError):
            return jsonify({
                'error': 'Age and BMI must be valid numbers'
            }), 400
        
        # Validate categorical fields
        family_history = data['FamilyHistory']
        smoking = data['Smoking']
        alcohol = data['Alcohol']
        
        valid_family = ['yes', 'no', 'unknown']
        valid_smoking = ['never', 'former', 'current']
        valid_alcohol = ['none', 'occasional', 'moderate', 'heavy']
        
        if family_history not in valid_family:
            return jsonify({
                'error': f'FamilyHistory must be one of: {valid_family}'
            }), 400
        
        if smoking not in valid_smoking:
            return jsonify({
                'error': f'Smoking must be one of: {valid_smoking}'
            }), 400
        
        if alcohol not in valid_alcohol:
            return jsonify({
                'error': f'Alcohol must be one of: {valid_alcohol}'
            }), 400
        
        # Calculate health score
        score = 20  # Base score
        
        # BMI contribution
        if bmi > 30:
            score += 10
        elif bmi > 25:
            score += 5
        
        # Age contribution
        if age > 45:
            score += 10
        elif age > 35:
            score += 5
        
        # Family history contribution
        if family_history == 'yes':
            score += 10
        elif family_history == 'unknown':
            score += 5
        
        # Smoking contribution
        if smoking == 'current':
            score += 5
        elif smoking == 'former':
            score += 2
        
        # Alcohol contribution
        if alcohol in ['moderate', 'heavy']:
            score += 5
        elif alcohol == 'occasional':
            score += 2
        
        # Cap at 100
        score = min(score, 100)
        
        # Determine risk level
        if score <= 40:
            risk_level = "Low"
        elif score <= 60:
            risk_level = "Medium"
        else:
            risk_level = "High"
        
        return jsonify({
            'health_score': score,
            'risk_level': risk_level,
            'factors': {
                'bmi_contribution': 10 if bmi > 30 else 5 if bmi > 25 else 0,
                'age_contribution': 10 if age > 45 else 5 if age > 35 else 0,
                'family_contribution': 10 if family_history == 'yes' else 5 if family_history == 'unknown' else 0,
                'smoking_contribution': 5 if smoking == 'current' else 2 if smoking == 'former' else 0,
                'alcohol_contribution': 5 if alcohol in ['moderate', 'heavy'] else 2 if alcohol == 'occasional' else 0
            }
        })
        
    except Exception as e:
        print(f"Error in health score calculation: {e}")
        return jsonify({
            'error': 'Health score service temporarily unavailable'
        }), 500

# ========================================
# CHATBOT ENDPOINT
# ========================================

@app.route('/chatbot', methods=['POST'])
def chatbot():
    """
    Health assistant chatbot using external API
    """
    try:
        data = request.get_json()
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({
                'error': 'Message is required'
            }), 400
        
        # System prompt for health assistant
        system_prompt = """You are a health assistant chatbot. Give general health guidance only. 
        Do not diagnose diseases. Do not prescribe medicines. For serious symptoms, advise consulting a doctor.
        Be helpful, professional, and concise."""
        
        # Try OpenAI API (you can replace with any other API)
        try:
            # Check for OpenAI API key
            openai_key = os.getenv('OPENAI_API_KEY')
            if openai_key:
                response = requests.post(
                    'https://api.openai.com/v1/chat/completions',
                    headers={
                        'Authorization': f'Bearer {openai_key}',
                        'Content-Type': 'application/json'
                    },
                    json={
                        'model': 'gpt-3.5-turbo',
                        'messages': [
                            {'role': 'system', 'content': system_prompt},
                            {'role': 'user', 'content': message}
                        ],
                        'max_tokens': 300,
                        'temperature': 0.7
                    },
                    timeout=10
                )
                
                if response.status_code == 200:
                    reply = response.json()['choices'][0]['message']['content']
                    return jsonify({'reply': reply})
        
        except Exception as api_error:
            print(f"External API error: {api_error}")
        
        # Fallback to rule-based responses
        reply = get_fallback_response(message)
        return jsonify({'reply': reply})
        
    except Exception as e:
        print(f"Error in chatbot: {e}")
        return jsonify({
            'error': 'Chatbot service temporarily unavailable'
        }), 500

def get_fallback_response(message):
    """
    Rule-based fallback responses when external API is unavailable
    """
    message_lower = message.lower()
    
    # Health advice keywords
    if any(word in message_lower for word in ['diet', 'food', 'eat', 'nutrition']):
        return "For a healthy diet, focus on: • More fruits and vegetables • Whole grains • Lean proteins • Limited sugar and salt • Plenty of water • Portion control"
    
    elif any(word in message_lower for word in ['exercise', 'workout', 'fitness', 'active']):
        return "Regular exercise is crucial: • Aim for 150 minutes moderate activity weekly • Include strength training • Start with 10-15 minute walks • Find activities you enjoy • Stay consistent"
    
    elif any(word in message_lower for word in ['sleep', 'rest', 'tired']):
        return "Good sleep is essential: • Aim for 7-9 hours nightly • Maintain consistent schedule • Avoid screens before bed • Create comfortable sleep environment"
    
    elif any(word in message_lower for word in ['stress', 'anxiety', 'mental health']):
        return "Stress management techniques: • Deep breathing exercises • Regular physical activity • Adequate sleep • Social connections • Professional help when needed"
    
    elif any(word in message_lower for word in ['symptom', 'sick', 'pain', 'emergency']):
        return "For serious symptoms like chest pain, difficulty breathing, severe pain, or other emergencies, please seek immediate medical attention or call emergency services."
    
    elif any(word in message_lower for word in ['prevent', 'avoid', 'reduce risk']):
        return "Prevention strategies: • Regular health check-ups • Balanced diet • Regular exercise • Adequate sleep • Stress management • Avoid smoking and limit alcohol"
    
    else:
        return "I'm here to help with general health guidance. You can ask me about diet, exercise, sleep, stress management, or prevention strategies. For specific medical concerns, please consult a healthcare professional."

# ========================================
# HEALTH CHECK ENDPOINT
# ========================================

@app.route('/health', methods=['GET'])
def health_check():
    """Check if backend is running"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'ml_model_loaded': model is not None,
        'scaler_loaded': scaler is not None
    })

# ========================================
# ERROR HANDLERS
# ========================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

# ========================================
# START SERVER
# ========================================

if __name__ == '__main__':
    # Load ML model on startup
    load_ml_model()
    
    print("🚀 Disease Risk Predictor Backend Starting...")
    print("📊 Available endpoints:")
    print("  POST /predict/diabetes - ML-based diabetes prediction")
    print("  POST /predict/health-score - Rule-based health score")
    print("  POST /chatbot - Health assistant chatbot")
    print("  GET  /health - Health check")
    print("🔗 Backend running on: http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
