#!/usr/bin/env python3
"""
Diabetes Risk Assessment Tool - Backend API
==========================================
Flask backend for Vercel deployment
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
import joblib
import os

# Initialize Flask app
app = Flask(__name__)
CORS(app, origins=["*"])  # Allow all origins for Vercel deployment

# Global variables
model = None
scaler = None

def load_model():
    """Load the trained model and scaler"""
    global model, scaler
    
    try:
        # Load model files
        model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
        scaler_path = os.path.join(os.path.dirname(__file__), 'scaler.pkl')
        
        model = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        print("✅ Model and scaler loaded successfully")
        return True
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return False

# Load model on startup
load_model()

@app.route('/', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Diabetes Risk Assessment API is running',
        'model_loaded': model is not None and scaler is not None
    })

@app.route('/api/predict', methods=['POST'])
def predict():
    """
    Predict diabetes risk based on input features
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        # Extract features in exact training order
        features = [
            float(data.get('pregnancies', 0)),
            float(data.get('glucose', 100)),
            float(data.get('bloodPressure', 80)),
            float(data.get('skinThickness', 20)),
            float(data.get('insulin', 80)),
            float(data.get('bmi', 25)),
            float(data.get('diabetesPedigreeFunction', 0.5)),
            float(data.get('age', 30))
        ]
        
        # Scale features
        features_scaled = scaler.transform([features])
        
        # Get probability prediction
        probability = model.predict_proba(features_scaled)[0][1]
        risk_percentage = round(probability * 100, 2)
        
        # Determine risk level based on probability thresholds
        if probability >= 0.50:
            risk_level = "High Risk"
        elif probability >= 0.30:
            risk_level = "Medium Risk"
        else:
            risk_level = "Low Risk"
        
        # Generate main reasons based on medical thresholds
        main_reasons = []
        glucose = float(data.get('glucose', 100))
        bp = float(data.get('bloodPressure', 80))
        bmi = float(data.get('bmi', 25))
        age = float(data.get('age', 30))
        dpf = float(data.get('diabetesPedigreeFunction', 0.5))
        
        if glucose > 140:
            main_reasons.append("High glucose level")
        if bp > 130:
            main_reasons.append("High blood pressure")
        if bmi < 18.5 or bmi > 30:
            main_reasons.append("Abnormal BMI")
        if age > 60:
            main_reasons.append("Age-related risk")
        if dpf > 0.5:
            main_reasons.append("Genetic risk factor")
        
        result = {
            "risk_percentage": risk_percentage,
            "risk_level": risk_level,
            "main_reasons": main_reasons
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

@app.route('/api/chat', methods=['POST'])
def chat():
    """
    Health chatbot endpoint
    """
    try:
        data = request.get_json()
        
        if not data or 'user_question' not in data:
            return jsonify({'error': 'user_question is required'}), 400
        
        user_question = data['user_question'].lower()
        latest_prediction = data.get('latest_prediction', {})
        
        # Extract prediction data
        risk_percentage = latest_prediction.get('risk_percentage', 50)
        risk_level = latest_prediction.get('risk_level', 'Medium Risk')
        input_values = latest_prediction.get('input_values', {})
        
        # Generate chatbot response
        response = generate_chatbot_response(user_question, risk_percentage, risk_level, input_values)
        
        return jsonify({'reply': response})
        
    except Exception as e:
        return jsonify({'error': f'Chat failed: {str(e)}'}), 500

@app.route('/api/health-plan', methods=['POST'])
def health_plan():
    """
    Generate 30-day health plan
    """
    try:
        data = request.get_json()
        
        if not data or 'risk_level' not in data:
            return jsonify({'error': 'risk_level is required'}), 400
        
        risk_level = data['risk_level']
        input_values = data.get('input_values', {})
        
        plan = generate_30_day_plan_structured(risk_level, input_values)
        
        return jsonify(plan)
        
    except Exception as e:
        return jsonify({'error': f'Health plan generation failed: {str(e)}'}), 500

def generate_chatbot_response(question, risk_percentage, risk_level, input_values):
    """Generate friendly chatbot responses"""
    
    glucose = float(input_values.get('glucose', 100))
    bp = float(input_values.get('bloodPressure', 80))
    bmi = float(input_values.get('bmi', 25))
    age = float(input_values.get('age', 30))
    dpf = float(input_values.get('diabetesPedigreeFunction', 0.5))
    
    question_lower = question.lower()
    
    # Greeting intent
    if any(word in question_lower for word in ['hi', 'hello', 'hey']):
        return f"Hi there! 👋 I've reviewed your health assessment and you have {risk_level} ({risk_percentage}%). I'm here to help explain your results, suggest improvements, or answer any questions about your health factors. What would you like to know?"
    
    # General help intent
    elif any(phrase in question_lower for phrase in ['what should i do', 'help me', 'how to improve']):
        if risk_level == "High Risk":
            priority_factors = []
            if glucose > 140:
                priority_factors.append(f"glucose control (yours: {glucose} mg/dL)")
            if bp > 130:
                priority_factors.append(f"blood pressure management (yours: {bp} mmHg)")
            if bmi > 30 or bmi < 18.5:
                priority_factors.append(f"weight management (BMI: {bmi:.1f})")
            
            if priority_factors:
                return f"Great question! 😊 Since you have {risk_level}, I'd recommend focusing on: {', '.join(priority_factors)}. Start with small changes like reducing sugar, walking daily, and monitoring your health."
            else:
                return f"With {risk_level}, focus on overall lifestyle improvements: balanced diet, regular exercise, stress management, and regular health check-ups."
        
        elif risk_level == "Medium Risk":
            return f"That's smart thinking! 👍 With {risk_level}, you're in a great position to prevent future problems. Focus on maintaining healthy habits: balanced nutrition, regular activity, and monitoring key values like glucose ({glucose}) and BP ({bp})."
        
        else:
            return f"Excellent question! 🌟 You have {risk_level}, which is great! Keep up your healthy lifestyle. Continue with balanced eating, regular exercise, and routine health monitoring."
    
    # Why risk intent
    elif any(phrase in question_lower for phrase in ['why is my risk', 'why do i have', 'what causes']):
        reasons = []
        
        if glucose > 140:
            reasons.append(f"elevated glucose ({glucose} mg/dL - healthy is <140)")
        if bp > 130:
            reasons.append(f"high blood pressure ({bp} mmHg - healthy is <130)")
        if bmi < 18.5:
            reasons.append(f"underweight BMI ({bmi:.1f} - healthy is 18.5-30)")
        elif bmi > 30:
            reasons.append(f"high BMI ({bmi:.1f} - healthy is <30)")
        if age > 60:
            reasons.append(f"age factor ({age} years - risk increases after 60)")
        if dpf > 0.5:
            reasons.append(f"genetic predisposition (family history factor: {dpf:.2f})")
        
        if reasons:
            return f"Good question! 🤔 Your {risk_level} ({risk_percentage}%) is mainly due to: {', '.join(reasons)}. The ML model analyzes how these factors combine to assess diabetes risk."
        else:
            return f"Your {risk_level} ({risk_percentage}%) comes from the ML model's analysis of all your health factors combined. While no single factor is extremely high, the overall pattern suggests this risk level."
    
    # Default response
    else:
        return f"I want to help you with your {risk_level}! 😊 I can explain why you have this risk level, discuss specific factors (glucose, BP, BMI, age), or provide improvement strategies. What would you like to know more about?"

def generate_30_day_plan_structured(risk_level, input_values):
    """Generate structured 30-day health plan"""
    
    glucose = float(input_values.get('glucose', 100))
    bp = float(input_values.get('bloodPressure', 80))
    bmi = float(input_values.get('bmi', 25))
    age = float(input_values.get('age', 30))
    
    if risk_level == 'Low Risk':
        plan = {
            "week1": "🎯 MAINTENANCE PHASE\n• Continue current healthy lifestyle\n• Track daily: weight, BP, meals\n• Add 10-minute walks after meals\n• Sleep 7-8 hours consistently",
            "week2": "🥗 OPTIMIZE NUTRITION\n• Increase vegetables to 5 servings daily\n• Choose whole grains over refined carbs\n• Maintain balanced portions\n• Stay hydrated with 8 glasses water daily",
            "week3": "💪 ENHANCE FITNESS\n• Continue regular physical activity\n• Add variety: swimming, cycling, dancing\n• Include 2 strength training sessions weekly\n• Take active breaks during work",
            "week4": "📊 PREVENTIVE MONITORING\n• Schedule annual health check-up\n• Continue healthy eating patterns\n• Set long-term wellness goals\n• Maintain all established healthy habits"
        }
    
    elif risk_level == 'Medium Risk':
        plan = {
            "week1": f"🚨 IMPROVEMENT PHASE\n• Monitor BP daily (current: {bp} mmHg, target: <130)\n• Check blood sugar weekly (current: {glucose} mg/dL, target: <140)\n• Reduce sodium to <2000mg/day\n• Start food diary to track eating patterns",
            "week2": f"🥗 DIETARY IMPROVEMENTS\n• Follow DASH diet: fruits, vegetables, lean proteins\n• Cut added sugars by 50% to help glucose levels\n• Increase fiber to 25-30g daily\n• Control portions to support BMI {bmi:.1f} (target: 18.5-30)",
            "week3": f"💪 INCREASE ACTIVITY\n• Walk briskly 30 minutes, 5 days/week\n• Add resistance training 2x/week\n• Take movement breaks every hour\n• Consider age-appropriate activities (age {age})",
            "week4": "📊 PROGRESS REVIEW\n• Schedule doctor visit to review progress\n• Plan sustainable long-term habits\n• Set up monthly health metric tracking\n• Adjust plan based on improvements"
        }
    
    else:  # High Risk
        plan = {
            "week1": f"🚨 IMMEDIATE RISK REDUCTION\n• URGENT: Schedule doctor appointment within 1 week\n• Monitor BP twice daily (current: {bp} mmHg, critical >130)\n• Check blood sugar daily (current: {glucose} mg/dL, critical >140)\n• Eliminate all high-risk foods immediately",
            "week2": f"🥗 STRICT DIETARY INTERVENTION\n• Follow medical nutrition therapy plan\n• Reduce sodium to <1500mg/day\n• Cut added sugars by 75%\n• Focus on weight management (current BMI: {bmi:.1f}, critical >30 or <18.5)",
            "week3": f"💪 SUPERVISED ACTIVITY\n• Start with gentle activity (get doctor clearance first)\n• Gradually increase as medically approved\n• Add resistance training if cleared by doctor\n• Consider age {age} and current health status",
            "week4": "📊 MEDICAL FOLLOW-UP\n• Follow up with doctor for medication review\n• Continue strict monitoring of all vital signs\n• Adjust treatment plan as prescribed\n• Plan long-term medical management strategy"
        }
    
    return plan

# Vercel serverless function handler
def handler(request):
    return app(request.environ, lambda status, headers: None)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)