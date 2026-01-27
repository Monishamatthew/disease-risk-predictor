"""
Enhanced Disease Risk Predictor - Flask Backend
===============================================
Features: Smart Risk Explanation + Intelligent Chatbot
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Global variables
model = None
scaler = None
latest_user_data = {}
latest_prediction_result = {}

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
# MEDICAL THRESHOLDS AND ANALYSIS
# ========================================

MEDICAL_THRESHOLDS = {
    'Glucose': {
        'normal': (70, 99),
        'prediabetes': (100, 125),
        'diabetes': (126, float('inf')),
        'unit': 'mg/dL'
    },
    'BloodPressure': {
        'normal': (60, 79),
        'elevated': (80, 89),
        'high': (90, float('inf')),
        'unit': 'mmHg (diastolic)'
    },
    'BMI': {
        'normal': (18.5, 24.9),
        'overweight': (25, 29.9),
        'obese': (30, float('inf')),
        'unit': 'kg/m²'
    },
    'Age': {
        'young': (18, 44),
        'middle': (45, 64),
        'senior': (65, float('inf')),
        'unit': 'years'
    }
}

def analyze_medical_values(user_data):
    """Analyze user values against medical thresholds"""
    analysis = {}
    risk_factors = []
    
    for param, value in user_data.items():
        if param in MEDICAL_THRESHOLDS and value > 0:
            thresholds = MEDICAL_THRESHOLDS[param]
            status = 'normal'
            
            for status_name, (min_val, max_val) in thresholds.items():
                if status_name == 'unit':
                    continue
                if min_val <= value <= max_val:
                    status = status_name
                    break
            
            # Determine impact level
            if status in ['diabetes', 'high', 'obese', 'senior']:
                impact = 'Major'
            elif status in ['prediabetes', 'elevated', 'overweight', 'middle']:
                impact = 'Moderate'
            else:
                impact = 'Minor'
            
            analysis[param] = {
                'value': value,
                'status': status.title(),
                'impact': impact,
                'unit': thresholds['unit']
            }
            
            if impact in ['Major', 'Moderate']:
                risk_factors.append({
                    'factor': param,
                    'status': status.title(),
                    'impact': impact,
                    'value': value,
                    'unit': thresholds['unit']
                })
    
    # Sort by impact (Major first)
    risk_factors.sort(key=lambda x: {'Major': 3, 'Moderate': 2, 'Minor': 1}[x['impact']], reverse=True)
    
    return analysis, risk_factors[:3]  # Top 3 factors

def generate_risk_summary(risk_factors, risk_level):
    """Generate plain English risk summary"""
    if not risk_factors:
        return "Your health indicators are within normal ranges."
    
    major_factors = [f for f in risk_factors if f['impact'] == 'Major']
    moderate_factors = [f for f in risk_factors if f['impact'] == 'Moderate']
    
    if risk_level == 'High':
        if major_factors:
            factor_names = [f['factor'] for f in major_factors[:2]]
            return f"Your risk is high mainly due to elevated {' and '.join(factor_names)}."
        else:
            return f"Your risk is high due to multiple moderate risk factors including {moderate_factors[0]['factor']}."
    
    elif risk_level == 'Medium':
        if moderate_factors:
            factor_names = [f['factor'] for f in moderate_factors[:2]]
            return f"Your risk is moderate primarily due to {' and '.join(factor_names)}."
        else:
            return "Your risk is moderate due to borderline values in several health indicators."
    
    else:  # Low
        return "Your risk is low with most health indicators within normal ranges."

# ========================================
# ENHANCED DIABETES PREDICTION
# ========================================

@app.route('/predict/diabetes', methods=['POST'])
def predict_diabetes():
    """
    Enhanced ML-based diabetes prediction with smart explanation
    """
    try:
        global latest_user_data, latest_prediction_result
        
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
        
        # Store user data for chatbot
        latest_user_data = data.copy()
        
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
        
        # Analyze medical values
        analysis, contributing_factors = analyze_medical_values(data)
        
        # Generate risk summary
        risk_summary = generate_risk_summary(contributing_factors, risk_level)
        
        # Store prediction result for chatbot
        latest_prediction_result = {
            'risk_percentage': round(diabetes_probability * 100, 1),
            'risk_level': risk_level,
            'risk_summary': risk_summary,
            'contributing_factors': contributing_factors,
            'probability': round(diabetes_probability, 3)
        }
        
        return jsonify(latest_prediction_result)
        
    except Exception as e:
        print(f"Error in diabetes prediction: {e}")
        return jsonify({
            'error': 'Prediction service temporarily unavailable'
        }), 500

# ========================================
# INTELLIGENT CHATBOT
# ========================================

@app.route('/chatbot', methods=['POST'])
def intelligent_chatbot():
    """
    Intelligent health assistant chatbot that reads user data
    """
    try:
        data = request.get_json()
        message = data.get('message', '').strip().lower()
        
        if not message:
            return jsonify({
                'error': 'Message is required'
            }), 400
        
        # Generate contextual response
        reply = generate_intelligent_response(message, latest_user_data, latest_prediction_result)
        
        return jsonify({'reply': reply})
        
    except Exception as e:
        print(f"Error in chatbot: {e}")
        return jsonify({
            'error': 'Chatbot service temporarily unavailable'
        }), 500

def generate_intelligent_response(message, user_data, prediction_result):
    """Generate intelligent responses based on user data and intent"""
    
    # Check if we have user data
    if not user_data:
        return "Please complete the health assessment first, and I'll be able to provide personalized advice based on your specific health indicators."
    
    # WHY-based questions
    if any(word in message for word in ['why', 'reason', 'cause', 'main factor', 'contributing']):
        return explain_why_risk(user_data, prediction_result)
    
    # WHAT questions about specific values
    elif any(word in message for word in ['what', 'which', 'dangerous', 'concerning', 'problem']):
        return explain_what_is_dangerous(user_data, prediction_result)
    
    # HOW-to-improve questions
    elif any(word in message for word in ['how', 'improve', 'reduce', 'lower', 'advice', 'recommendation']):
        return provide_improvement_advice(user_data, prediction_result)
    
    # IF-THEN scenarios
    elif any(word in message for word in ['if', 'when', 'happen', 'effect']):
        return explain_scenarios(user_data, prediction_result)
    
    # Specific parameter questions
    elif 'bp' in message or 'blood pressure' in message:
        return explain_blood_pressure(user_data)
    
    elif 'glucose' in message or 'sugar' in message:
        return explain_glucose(user_data)
    
    elif 'bmi' in message or 'weight' in message:
        return explain_bmi(user_data)
    
    # Risk level questions
    elif 'risk' in message:
        return explain_risk_level(user_data, prediction_result)
    
    # Default response
    else:
        return "I can help you understand your health assessment. Ask me why your risk level is what it is, which values are concerning, or how to improve your health indicators."

def explain_why_risk(user_data, prediction_result):
    """Explain why the user has their current risk level"""
    risk_level = prediction_result.get('risk_level', 'Medium')
    contributing_factors = prediction_result.get('contributing_factors', [])
    
    if not contributing_factors:
        return "Your health indicators are generally within normal ranges, which is why your risk is low."
    
    if risk_level == 'High':
        major_factors = [f for f in contributing_factors if f['impact'] == 'Major']
        if major_factors:
            factors_text = ', '.join([f"{f['factor']} ({f['value']} {f['unit']})" for f in major_factors])
            return f"Your risk is high primarily because of elevated {factors_text}. These values significantly increase your diabetes risk and should be addressed with your healthcare provider."
    
    elif risk_level == 'Medium':
        moderate_factors = [f for f in contributing_factors if f['impact'] == 'Moderate']
        if moderate_factors:
            factors_text = ', '.join([f"{f['factor']} ({f['value']} {f['unit']})" for f in moderate_factors])
            return f"Your risk is moderate mainly due to {factors_text}. These values are above optimal ranges but can be improved with lifestyle changes."
    
    return "Based on your health indicators, your current risk level reflects the combination of all your measured values."

def explain_what_is_dangerous(user_data, prediction_result):
    """Identify which specific values are concerning"""
    contributing_factors = prediction_result.get('contributing_factors', [])
    
    if not contributing_factors:
        return "None of your values are in dangerous ranges. All your health indicators are within normal limits."
    
    major_factors = [f for f in contributing_factors if f['impact'] == 'Major']
    moderate_factors = [f for f in contributing_factors if f['impact'] == 'Moderate']
    
    response = "Here are your concerning values:\n\n"
    
    if major_factors:
        response += "🚨 **Major Concerns:**\n"
        for factor in major_factors:
            response += f"• {factor['factor']}: {factor['value']} {factor['unit']} (High)\n"
    
    if moderate_factors:
        response += "\n⚠️ **Moderate Concerns:**\n"
        for factor in moderate_factors:
            response += f"• {factor['factor']}: {factor['value']} {factor['unit']} (Elevated)\n"
    
    response += "\nFocus on improving these values first, as they have the biggest impact on your overall risk."
    
    return response

def provide_improvement_advice(user_data, prediction_result):
    """Provide specific improvement advice based on user data"""
    advice = []
    
    # Glucose advice
    glucose = user_data.get('Glucose', 0)
    if glucose >= 100:
        advice.append("🍎 **For Glucose ({glucose} mg/dL):** Reduce refined carbs, increase fiber, eat smaller frequent meals, and consider a 30-minute walk after meals.")
    
    # Blood pressure advice
    bp = user_data.get('BloodPressure', 0)
    if bp >= 80:
        advice.append("🧂 **For Blood Pressure ({bp} mmHg):** Reduce sodium to <1500mg/day, increase potassium-rich foods, maintain healthy weight, and do regular aerobic exercise.")
    
    # BMI advice
    bmi = user_data.get('BMI', 0)
    if bmi >= 25:
        advice.append("⚖️ **For BMI ({bmi}):** Aim for 5-10% weight reduction through portion control, balanced nutrition, and 150 minutes of moderate exercise weekly.")
    
    # Age advice
    age = user_data.get('Age', 0)
    if age >= 45:
        advice.append("📅 **For Age ({age}):** Schedule regular health screenings, maintain muscle mass with strength training, and prioritize preventive care.")
    
    if not advice:
        advice.append("✅ Your health indicators look good! Maintain your current healthy lifestyle with regular exercise and balanced nutrition.")
    
    return "\n\n".join(advice)

def explain_scenarios(user_data, prediction_result):
    """Explain what-if scenarios"""
    if 'sugar' in message or 'glucose' in message:
        current_glucose = user_data.get('Glucose', 100)
        if current_glucose > 100:
            reduction = current_glucose - 100
            return f"If you reduce your glucose from {current_glucose} to 100 mg/dL (a {reduction} point reduction), your diabetes risk could decrease by approximately 15-20%. This can be achieved through diet changes, exercise, and weight management."
        else:
            return "Your glucose is already in a good range. Maintaining current levels will help keep your diabetes risk low."
    
    elif 'weight' in message or 'bmi' in message:
        current_bmi = user_data.get('BMI', 25)
        if current_bmi > 25:
            reduction = min(5, current_bmi - 22)  # Target BMI 22-24
            return f"Losing enough weight to reduce your BMI from {current_bmi} to {current_bmi - reduction} could lower your diabetes risk by 25-30%. This typically requires a 500-750 calorie daily deficit through diet and exercise."
        else:
            return "Your BMI is in a healthy range. Maintaining your current weight will help minimize diabetes risk."
    
    else:
        return "I can help you understand how specific changes might affect your risk. Ask about reducing glucose, blood pressure, or weight."

def explain_blood_pressure(user_data):
    """Explain blood pressure specifically"""
    bp = user_data.get('BloodPressure', 0)
    
    if bp >= 90:
        return f"Your blood pressure is {bp} mmHg, which is high. This puts strain on your heart and kidneys, increasing diabetes risk. Target: <80 mmHg through reduced sodium, regular exercise, and stress management."
    elif bp >= 80:
        return f"Your blood pressure is {bp} mmHg, which is elevated. This is an early warning sign. Small changes in diet and exercise can bring it to normal levels."
    else:
        return f"Your blood pressure is {bp} mmHg, which is normal. Great job! Maintain this through regular exercise and a heart-healthy diet."

def explain_glucose(user_data):
    """Explain glucose specifically"""
    glucose = user_data.get('Glucose', 0)
    
    if glucose >= 126:
        return f"Your glucose is {glucose} mg/dL, which is in the diabetic range. This indicates your body has difficulty processing sugar. Immediate medical consultation is recommended."
    elif glucose >= 100:
        return f"Your glucose is {glucose} mg/dL, indicating prediabetes. This is reversible! Focus on reducing refined carbs, increasing fiber, and losing 5-7% of body weight."
    else:
        return f"Your glucose is {glucose} mg/dL, which is normal. Continue with balanced meals and regular physical activity to maintain this."

def explain_bmi(user_data):
    """Explain BMI specifically"""
    bmi = user_data.get('BMI', 0)
    
    if bmi >= 30:
        return f"Your BMI is {bmi}, classified as obese. This significantly increases insulin resistance and diabetes risk. A 5-10% weight reduction can dramatically improve your health."
    elif bmi >= 25:
        return f"Your BMI is {bmi}, classified as overweight. This increases diabetes risk moderately. Small, sustainable changes in diet and activity can help."
    else:
        return f"Your BMI is {bmi}, which is normal. This helps protect against diabetes. Maintain your healthy lifestyle!"

def explain_risk_level(user_data, prediction_result):
    """Explain the overall risk level"""
    risk_level = prediction_result.get('risk_level', 'Medium')
    risk_percentage = prediction_result.get('risk_percentage', 50)
    
    explanation = f"Your risk level is {risk_level} ({risk_percentage}%). "
    
    if risk_level == 'High':
        explanation += "This means you have significant risk factors that require immediate attention. Consult with a healthcare provider for a comprehensive management plan."
    elif risk_level == 'Medium':
        explanation += "This indicates moderate risk that can be significantly reduced through lifestyle modifications. Focus on the concerning indicators we identified."
    else:
        explanation += "This is good news! Your health indicators are mostly within normal ranges. Continue your healthy habits and regular check-ups."
    
    return explanation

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
        'scaler_loaded': scaler is not None,
        'features': ['Smart Risk Explanation', 'Intelligent Chatbot', 'ML Prediction']
    })

# ========================================
# START SERVER
# ========================================

if __name__ == '__main__':
    # Load ML model on startup
    load_ml_model()
    
    print("🚀 Enhanced Disease Risk Predictor Backend Starting...")
    print("📊 Features:")
    print("  ✅ Smart Risk Explanation")
    print("  ✅ Intelligent Chatbot (reads user data)")
    print("  ✅ ML-based Diabetes Prediction")
    print("🔗 Backend running on: http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
