"""
ENHANCED Disease Risk Prediction System
=======================================
Placement-Ready ML Project with Intelligent Health Assistant
Author: Senior ML + Full Stack Mentor

ENHANCED FEATURES:
✅ FEATURE 1: Smart Risk Explanation
✅ FEATURE 2: Intelligent Chatbot (Core)
✅ FEATURE 3: 30-Day Personalized Plan
✅ FEATURE 4: Health Score Dashboard
✅ FEATURE 5: User Journey Flow
✅ FEATURE 6: Data Transparency (Viva Boost)
✅ FEATURE 7: Error-Proofing
"""

from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os
import re
from datetime import datetime

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Global variables
model = None
scaler = None
model_accuracy = 0
dataset_info = {}

# ========================================
# ENHANCED DATA HANDLING
# ========================================

def load_and_prepare_data():
    """Enhanced data loading with transparency info"""
    global dataset_info
    
    print("📊 ENHANCED DATA HANDLING")
    print("=" * 50)
    
    # Load diabetes dataset
    df = pd.read_csv('data/diabetes.csv')
    print(f"✅ Dataset loaded: {df.shape[0]} samples, {df.shape[1]} features")
    
    # Store dataset info for transparency
    dataset_info = {
        'name': 'Pima Indians Diabetes Dataset',
        'samples': df.shape[0],
        'features': df.shape[1] - 1,
        'target': 'Outcome (0=No Diabetes, 1=Diabetes)',
        'source': 'National Institute of Diabetes and Digestive and Kidney Diseases',
        'description': 'Medical data from Pima Indian women aged 21+ years'
    }
    
    # Feature columns and target
    feature_columns = [col for col in df.columns if col != 'Outcome']
    X = df[feature_columns]
    y = df['Outcome']
    
    # Enhanced data cleaning
    columns_to_fix = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
    for col in columns_to_fix:
        if col in X.columns:
            X[col] = X[col].replace(0, X[col].median())
    
    print("✅ Data cleaned and prepared")
    
    # Split and return
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    return X_train, X_test, y_train, y_test, feature_columns

def train_enhanced_model():
    """Enhanced model training with accuracy tracking"""
    global model, scaler, model_accuracy
    
    print("\n🤖 ENHANCED ML MODEL TRAINING")
    print("=" * 50)
    
    # Load and prepare data
    X_train, X_test, y_train, y_test, feature_columns = load_and_prepare_data()
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train Random Forest
    model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
    model.fit(X_train_scaled, y_train)
    
    # Calculate accuracy
    y_pred = model.predict(X_test_scaled)
    model_accuracy = accuracy_score(y_test, y_pred)
    
    print(f"✅ Model trained: Random Forest")
    print(f"✅ Accuracy: {model_accuracy:.2%}")
    
    # Save model
    joblib.dump(model, 'enhanced_model.pkl')
    joblib.dump(scaler, 'enhanced_scaler.pkl')
    print("✅ Enhanced model saved")
    
    return feature_columns

def load_enhanced_model():
    """Load enhanced model with fallback training"""
    global model, scaler
    
    if os.path.exists('enhanced_model.pkl') and os.path.exists('enhanced_scaler.pkl'):
        model = joblib.load('enhanced_model.pkl')
        scaler = joblib.load('enhanced_scaler.pkl')
        print("✅ Enhanced model loaded")
        return True
    else:
        print("🔄 Training new enhanced model...")
        train_enhanced_model()
        return True

# ========================================
# FEATURE 1: SMART RISK EXPLANATION
# ========================================

def get_medical_thresholds():
    """Medical thresholds for risk factor analysis"""
    return {
        'Glucose': {'normal': (70, 99), 'elevated': (100, 125), 'high': (126, 300)},
        'BloodPressure': {'normal': (60, 79), 'elevated': (80, 89), 'high': (90, 200)},
        'BMI': {'normal': (18.5, 24.9), 'elevated': (25, 29.9), 'high': (30, 50)},
        'Age': {'normal': (18, 44), 'elevated': (45, 64), 'high': (65, 100)},
        'Insulin': {'normal': (16, 166), 'elevated': (167, 250), 'high': (251, 500)},
        'SkinThickness': {'normal': (10, 22), 'elevated': (23, 32), 'high': (33, 100)},
        'Pregnancies': {'normal': (0, 2), 'elevated': (3, 5), 'high': (6, 20)}
    }

def analyze_risk_factors(user_input):
    """FEATURE 1: Analyze contributing factors with medical logic"""
    thresholds = get_medical_thresholds()
    contributing_factors = []
    
    # Map user input to medical features
    medical_values = {
        'Glucose': float(user_input.get('glucose', 100)),
        'BloodPressure': float(user_input.get('bloodPressure', 80)),
        'BMI': float(user_input.get('bmi', 25)),
        'Age': float(user_input.get('age', 30)),
        'Insulin': float(user_input.get('insulin', 80)),
        'SkinThickness': float(user_input.get('skinThickness', 20)),
        'Pregnancies': float(user_input.get('pregnancies', 0))
    }
    
    # Analyze each factor
    for factor, value in medical_values.items():
        if factor in thresholds:
            threshold = thresholds[factor]
            
            if value >= threshold['high'][0]:
                status = "High"
                impact = "Major" if factor in ['Glucose', 'BMI', 'BloodPressure'] else "Moderate"
            elif value >= threshold['elevated'][0]:
                status = "Elevated"
                impact = "Moderate"
            else:
                status = "Normal"
                impact = "Low"
            
            if status != "Normal":
                contributing_factors.append({
                    "factor": factor,
                    "value": value,
                    "status": status,
                    "impact": impact,
                    "normal_range": f"{threshold['normal'][0]}-{threshold['normal'][1]}"
                })
    
    # Sort by impact (Major first)
    contributing_factors.sort(key=lambda x: {'Major': 3, 'Moderate': 2, 'Low': 1}[x['impact']], reverse=True)
    
    return contributing_factors[:3]  # Top 3 factors

def generate_risk_summary(risk_percentage, contributing_factors):
    """Generate plain English risk summary"""
    if risk_percentage < 30:
        base_summary = "Your risk is low"
    elif risk_percentage < 70:
        base_summary = "Your risk is moderate"
    else:
        base_summary = "Your risk is high"
    
    if not contributing_factors:
        return f"{base_summary}. All your health indicators are within normal ranges."
    
    # Get top factors
    major_factors = [f['factor'] for f in contributing_factors if f['impact'] == 'Major']
    moderate_factors = [f['factor'] for f in contributing_factors if f['impact'] == 'Moderate']
    
    if major_factors:
        factors_text = " and ".join(major_factors).lower()
        return f"{base_summary} mainly due to elevated {factors_text}."
    elif moderate_factors:
        factors_text = " and ".join(moderate_factors[:2]).lower()
        return f"{base_summary} due to moderately elevated {factors_text}."
    else:
        return f"{base_summary} due to several minor risk factors."
# ========================================
# FEATURE 2: INTELLIGENT CHATBOT (CORE)
# ========================================

def detect_intent(user_question):
    """Detect user intent from question"""
    question_lower = user_question.lower()
    
    # Intent patterns
    intents = {
        'why_high_risk': ['why', 'high', 'risk', 'reason', 'cause'],
        'which_dangerous': ['which', 'dangerous', 'worst', 'main', 'biggest'],
        'specific_factor': ['bp', 'blood pressure', 'glucose', 'sugar', 'bmi', 'weight'],
        'what_if_reduce': ['what if', 'reduce', 'lower', 'improve', 'change'],
        'advice': ['advice', 'recommend', 'suggest', 'help', 'what should'],
        'plan': ['plan', '30 day', 'thirty day', 'program', 'schedule'],
        'explain_score': ['score', 'health score', 'rating', 'grade']
    }
    
    # Count matches for each intent
    intent_scores = {}
    for intent, keywords in intents.items():
        score = sum(1 for keyword in keywords if keyword in question_lower)
        if score > 0:
            intent_scores[intent] = score
    
    # Return best matching intent
    if intent_scores:
        return max(intent_scores, key=intent_scores.get)
    return 'general'

def generate_intelligent_response(user_question, user_data, prediction_result):
    """FEATURE 2: Intelligent chatbot with medical logic"""
    intent = detect_intent(user_question)
    
    # Extract data
    risk_percentage = prediction_result.get('risk_percentage', 50)
    risk_level = prediction_result.get('risk_level', 'Medium')
    contributing_factors = prediction_result.get('contributing_factors', [])
    health_score = prediction_result.get('health_score', 75)
    
    # Intent-based responses
    if intent == 'why_high_risk':
        if not contributing_factors:
            return f"Your risk is {risk_level} ({risk_percentage:.1f}%) but all your values are within normal ranges. This might be due to the combination of multiple minor factors or the natural uncertainty in medical predictions."
        
        explanations = []
        for factor in contributing_factors[:2]:  # Top 2 factors
            factor_name = factor['factor'].lower()
            value = factor['value']
            status = factor['status']
            normal_range = factor['normal_range']
            
            if factor_name == 'glucose':
                explanations.append(f"Your blood glucose ({value} mg/dL) is {status.lower()} (normal: {normal_range}). High glucose indicates your body may have difficulty processing sugar, increasing diabetes risk.")
            elif factor_name == 'bloodpressure':
                explanations.append(f"Your blood pressure ({value} mmHg) is {status.lower()} (normal: {normal_range}). Elevated blood pressure strains your cardiovascular system and often accompanies diabetes.")
            elif factor_name == 'bmi':
                explanations.append(f"Your BMI ({value:.1f}) is {status.lower()} (normal: {normal_range}). Higher BMI is associated with insulin resistance and increased diabetes risk.")
            else:
                explanations.append(f"Your {factor_name} ({value}) is {status.lower()} (normal: {normal_range}), contributing to your overall risk profile.")
        
        return f"Your risk is {risk_level} ({risk_percentage:.1f}%) because:\n\n" + "\n\n".join(explanations)
    
    elif intent == 'which_dangerous':
        if not contributing_factors:
            return "Good news! None of your health indicators are in the dangerous range. All values appear to be within acceptable limits."
        
        most_dangerous = contributing_factors[0]  # Highest impact factor
        factor_name = most_dangerous['factor']
        value = most_dangerous['value']
        impact = most_dangerous['impact']
        
        return f"Your {factor_name.lower()} ({value}) is the most concerning factor with {impact.lower()} impact on your diabetes risk. This should be your primary focus for improvement."
    
    elif intent == 'specific_factor':
        # Check which specific factor they're asking about
        question_lower = user_question.lower()
        
        if 'bp' in question_lower or 'blood pressure' in question_lower:
            bp_value = float(user_data.get('bloodPressure', 80))
            if bp_value >= 90:
                return f"Yes, your blood pressure ({bp_value} mmHg) is elevated and contributing to your risk. Normal blood pressure is below 80 mmHg. Consider reducing salt intake, exercising regularly, and managing stress."
            else:
                return f"Your blood pressure ({bp_value} mmHg) is actually within normal range and not a major contributor to your risk."
        
        elif 'glucose' in question_lower or 'sugar' in question_lower:
            glucose_value = float(user_data.get('glucose', 100))
            if glucose_value >= 100:
                return f"Yes, your blood glucose ({glucose_value} mg/dL) is elevated and a significant risk factor. Normal fasting glucose is below 100 mg/dL. Focus on reducing sugar intake and increasing fiber consumption."
            else:
                return f"Your blood glucose ({glucose_value} mg/dL) is within normal range and not contributing significantly to your risk."
        
        elif 'bmi' in question_lower or 'weight' in question_lower:
            bmi_value = float(user_data.get('bmi', 25))
            if bmi_value >= 25:
                return f"Your BMI ({bmi_value:.1f}) is above normal range and contributing to your risk. Healthy BMI is 18.5-24.9. Focus on portion control and regular exercise to achieve gradual weight loss."
            else:
                return f"Your BMI ({bmi_value:.1f}) is within healthy range and not a risk factor."
    
    elif intent == 'advice':
        if not contributing_factors:
            return "Your health indicators look good! To maintain your low risk:\n• Continue regular exercise (150 minutes/week)\n• Eat a balanced diet with plenty of vegetables\n• Monitor your health annually\n• Maintain a healthy weight\n• Don't smoke and limit alcohol"
        
        advice = ["Based on your risk factors, here's personalized advice:"]
        for factor in contributing_factors[:3]:
            factor_name = factor['factor'].lower()
            if factor_name == 'glucose':
                advice.append("🍎 GLUCOSE: Reduce sugar and refined carbs, increase fiber, eat smaller frequent meals")
            elif factor_name == 'bloodpressure':
                advice.append("💓 BLOOD PRESSURE: Reduce salt, exercise daily, manage stress, limit caffeine")
            elif factor_name == 'bmi':
                advice.append("⚖️ WEIGHT: Create calorie deficit, increase protein, strength training 2x/week")
            elif factor_name == 'age':
                advice.append("🕐 AGE: Focus on preventive care, regular screenings, maintain active lifestyle")
        
        return "\n\n".join(advice)
    
    elif intent == 'plan':
        return generate_30_day_plan(risk_level, contributing_factors, user_data)
    
    elif intent == 'explain_score':
        return f"Your Health Score is {health_score}/100. This score considers all your health indicators:\n• 80-100: Excellent health\n• 60-79: Good with room for improvement\n• 40-59: Needs attention\n• Below 40: High risk, seek medical advice\n\nYour score reflects your current diabetes risk level and overall health status."
    
    else:  # general
        return f"I'm your intelligent health assistant! I can help you understand your {risk_level} risk ({risk_percentage:.1f}%). Ask me:\n• 'Why is my risk high?'\n• 'Which value is most dangerous?'\n• 'What advice do you have?'\n• 'Give me a 30-day plan'\n• 'Explain my health score'"
# ========================================
# FEATURE 3: 30-DAY PERSONALIZED PLAN
# ========================================

def generate_30_day_plan(risk_level, contributing_factors, user_data):
    """FEATURE 3: Generate personalized 30-day improvement plan"""
    
    # Identify primary focus areas
    focus_areas = []
    for factor in contributing_factors[:2]:  # Top 2 factors
        factor_name = factor['factor'].lower()
        if factor_name == 'glucose':
            focus_areas.append('glucose_control')
        elif factor_name == 'bloodpressure':
            focus_areas.append('bp_control')
        elif factor_name == 'bmi':
            focus_areas.append('weight_management')
    
    # If no major factors, general health plan
    if not focus_areas:
        focus_areas = ['general_health']
    
    plan = {
        "title": f"Your Personalized 30-Day Health Plan ({risk_level} Risk)",
        "focus_areas": focus_areas,
        "phases": {}
    }
    
    # Phase 1: Days 1-10 (Foundation)
    phase1 = ["🏗️ FOUNDATION PHASE (Days 1-10): Building Healthy Habits"]
    
    if 'glucose_control' in focus_areas:
        phase1.extend([
            "• Replace sugary drinks with water or herbal tea",
            "• Eat protein with every meal to stabilize blood sugar",
            "• Take a 10-minute walk after each meal",
            "• Track your meals and identify high-sugar foods"
        ])
    
    if 'bp_control' in focus_areas:
        phase1.extend([
            "• Reduce salt intake to less than 2300mg daily",
            "• Practice deep breathing for 5 minutes twice daily",
            "• Start with 15-minute gentle walks",
            "• Monitor blood pressure if possible"
        ])
    
    if 'weight_management' in focus_areas:
        phase1.extend([
            "• Use smaller plates to control portions",
            "• Drink water before meals",
            "• Start food diary to track eating patterns",
            "• Begin with 20-minute daily walks"
        ])
    
    if 'general_health' in focus_areas:
        phase1.extend([
            "• Establish consistent sleep schedule (7-8 hours)",
            "• Add one extra serving of vegetables daily",
            "• Take stairs instead of elevators",
            "• Practice stress management techniques"
        ])
    
    plan["phases"]["phase1"] = "\n".join(phase1)
    
    # Phase 2: Days 11-20 (Improvement)
    phase2 = ["💪 IMPROVEMENT PHASE (Days 11-20): Intensifying Efforts"]
    
    if 'glucose_control' in focus_areas:
        phase2.extend([
            "• Switch to whole grain versions of bread, rice, pasta",
            "• Add 15g fiber daily through vegetables and legumes",
            "• Extend post-meal walks to 15 minutes",
            "• Learn to read nutrition labels for hidden sugars"
        ])
    
    if 'bp_control' in focus_areas:
        phase2.extend([
            "• Increase walking to 25-30 minutes daily",
            "• Add potassium-rich foods (bananas, spinach, avocados)",
            "• Practice progressive muscle relaxation",
            "• Limit caffeine to morning hours only"
        ])
    
    if 'weight_management' in focus_areas:
        phase2.extend([
            "• Add strength training 2x per week (bodyweight exercises)",
            "• Increase daily steps to 8,000-10,000",
            "• Plan and prep healthy meals for the week",
            "• Focus on lean proteins and healthy fats"
        ])
    
    if 'general_health' in focus_areas:
        phase2.extend([
            "• Increase exercise to 30 minutes, 5 days per week",
            "• Try new healthy recipes and cooking methods",
            "• Join a fitness class or find an exercise buddy",
            "• Schedule routine health check-up"
        ])
    
    plan["phases"]["phase2"] = "\n".join(phase2)
    
    # Phase 3: Days 21-30 (Stabilization)
    phase3 = ["🎯 STABILIZATION PHASE (Days 21-30): Making It Sustainable"]
    
    if 'glucose_control' in focus_areas:
        phase3.extend([
            "• Master meal timing - eat every 3-4 hours",
            "• Build a repertoire of 10 healthy, low-sugar meals",
            "• Consider continuous glucose monitoring if recommended",
            "• Plan for long-term dietary changes"
        ])
    
    if 'bp_control' in focus_areas:
        phase3.extend([
            "• Maintain consistent exercise routine",
            "• Master stress management techniques for daily use",
            "• Create a low-sodium meal plan you enjoy",
            "• Set up regular BP monitoring schedule"
        ])
    
    if 'weight_management' in focus_areas:
        phase3.extend([
            "• Establish sustainable exercise routine you enjoy",
            "• Create flexible meal plans for different situations",
            "• Set realistic long-term weight goals",
            "• Build support system for continued success"
        ])
    
    if 'general_health' in focus_areas:
        phase3.extend([
            "• Establish routines that fit your lifestyle",
            "• Set up systems for continued health monitoring",
            "• Plan for maintaining healthy habits long-term",
            "• Celebrate your progress and set new goals"
        ])
    
    plan["phases"]["phase3"] = "\n".join(phase3)
    
    # Add success metrics
    plan["success_metrics"] = [
        "📊 Track daily: Food intake, exercise, sleep quality",
        "📈 Weekly: Weight, energy levels, mood",
        "🎯 Monthly: Blood pressure, blood sugar (if possible)",
        "🏆 Overall: Improved energy, better sleep, reduced risk factors"
    ]
    
    # Format for display
    formatted_plan = f"{plan['title']}\n\n"
    formatted_plan += f"{plan['phases']['phase1']}\n\n"
    formatted_plan += f"{plan['phases']['phase2']}\n\n"
    formatted_plan += f"{plan['phases']['phase3']}\n\n"
    formatted_plan += "📊 SUCCESS METRICS:\n" + "\n".join(plan['success_metrics'])
    formatted_plan += "\n\n⚠️ Note: This is a general wellness plan. Consult healthcare professionals for medical advice."
    
    return formatted_plan

# ========================================
# FEATURE 4: HEALTH SCORE DASHBOARD
# ========================================

def calculate_health_score(user_input, contributing_factors):
    """FEATURE 4: Calculate Health Score (0-100)"""
    score = 100  # Start with perfect score
    
    # Deduct points based on risk factors
    for factor in contributing_factors:
        impact = factor['impact']
        status = factor['status']
        
        # Deduction based on impact and severity
        if impact == 'Major':
            if status == 'High':
                score -= 25
            elif status == 'Elevated':
                score -= 15
        elif impact == 'Moderate':
            if status == 'High':
                score -= 15
            elif status == 'Elevated':
                score -= 10
        else:  # Low impact
            if status == 'High':
                score -= 8
            elif status == 'Elevated':
                score -= 5
    
    # Ensure score doesn't go below 0
    score = max(0, score)
    
    return int(score)

def get_health_score_meaning(score):
    """Get health score interpretation"""
    if score >= 80:
        return {
            "category": "Excellent",
            "color": "#22c55e",
            "message": "Your health indicators are excellent! Keep up the great work.",
            "icon": "🌟"
        }
    elif score >= 60:
        return {
            "category": "Good",
            "color": "#f59e0b", 
            "message": "Your health is good with some room for improvement.",
            "icon": "👍"
        }
    elif score >= 40:
        return {
            "category": "Needs Attention",
            "color": "#f97316",
            "message": "Several health factors need attention. Focus on improvements.",
            "icon": "⚠️"
        }
    else:
        return {
            "category": "High Risk",
            "color": "#ef4444",
            "message": "Multiple risk factors detected. Consider consulting a healthcare provider.",
            "icon": "🚨"
        }
# ========================================
# FEATURE 7: ERROR-PROOFING
# ========================================

def validate_user_input(data):
    """FEATURE 7: Comprehensive input validation"""
    errors = []
    
    # Required fields with their valid ranges
    required_fields = {
        'pregnancies': (0, 20, 'Number of pregnancies'),
        'glucose': (50, 400, 'Blood glucose (mg/dL)'),
        'bloodPressure': (40, 200, 'Blood pressure (mmHg)'),
        'skinThickness': (0, 100, 'Skin thickness (mm)'),
        'insulin': (0, 500, 'Insulin level (mu U/ml)'),
        'bmi': (10, 60, 'BMI'),
        'diabetesPedigreeFunction': (0, 3, 'Diabetes pedigree function'),
        'age': (18, 120, 'Age (years)')
    }
    
    for field, (min_val, max_val, description) in required_fields.items():
        if field not in data:
            errors.append(f"Missing required field: {description}")
            continue
        
        try:
            value = float(data[field])
            if not (min_val <= value <= max_val):
                errors.append(f"{description} must be between {min_val} and {max_val}")
        except (ValueError, TypeError):
            errors.append(f"{description} must be a valid number")
    
    return errors

# ========================================
# ENHANCED API ENDPOINTS
# ========================================

@app.route('/predict', methods=['POST'])
def enhanced_predict():
    """Enhanced prediction with all new features"""
    try:
        data = request.get_json()
        
        # FEATURE 7: Input validation
        validation_errors = validate_user_input(data)
        if validation_errors:
            return jsonify({
                'error': 'Input validation failed',
                'details': validation_errors
            }), 400
        
        # Prepare features for ML model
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
        
        # Scale and predict
        features_scaled = scaler.transform([features])
        probability = model.predict_proba(features_scaled)[0][1]
        risk_percentage = round(probability * 100, 2)
        
        # Determine risk level
        if risk_percentage < 30:
            risk_level = "Low"
        elif risk_percentage < 70:
            risk_level = "Medium"
        else:
            risk_level = "High"
        
        # FEATURE 1: Smart Risk Explanation
        contributing_factors = analyze_risk_factors(data)
        risk_summary = generate_risk_summary(risk_percentage, contributing_factors)
        
        # FEATURE 4: Health Score
        health_score = calculate_health_score(data, contributing_factors)
        health_score_info = get_health_score_meaning(health_score)
        
        # Enhanced response with all features
        result = {
            "risk_percentage": risk_percentage,
            "risk_level": risk_level,
            "risk_summary": risk_summary,
            "contributing_factors": contributing_factors,
            "health_score": health_score,
            "health_score_info": health_score_info,
            "model_info": {
                "model_type": "Random Forest Classifier",
                "accuracy": f"{model_accuracy:.1%}",
                "features_used": 8,
                "dataset": dataset_info['name']
            }
        }
        
        # Store for chatbot
        app.config['last_prediction'] = {
            'result': result,
            'input_values': data
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'error': 'Prediction failed',
            'details': str(e)
        }), 500

@app.route('/chat', methods=['POST'])
def enhanced_chat():
    """FEATURE 2: Enhanced intelligent chatbot"""
    try:
        data = request.get_json()
        
        if not data or 'user_question' not in data:
            return jsonify({'error': 'user_question is required'}), 400
        
        user_question = data['user_question']
        latest_prediction = data.get('latest_prediction', {})
        
        # Get prediction data
        if latest_prediction:
            prediction_result = latest_prediction
            input_values = latest_prediction.get('input_values', {})
        elif 'last_prediction' in app.config:
            prediction_result = app.config['last_prediction']['result']
            input_values = app.config['last_prediction']['input_values']
        else:
            return jsonify({
                'reply': "Please complete a health assessment first, then I can provide personalized advice about your results!"
            })
        
        # Generate intelligent response
        response = generate_intelligent_response(user_question, input_values, prediction_result)
        
        return jsonify({'reply': response})
        
    except Exception as e:
        return jsonify({
            'error': 'Chat failed',
            'details': str(e)
        }), 500

@app.route('/health-plan', methods=['POST'])
def get_health_plan():
    """FEATURE 3: Get personalized 30-day plan"""
    try:
        if 'last_prediction' not in app.config:
            return jsonify({
                'error': 'No prediction data available. Please complete health assessment first.'
            }), 400
        
        prediction_result = app.config['last_prediction']['result']
        input_values = app.config['last_prediction']['input_values']
        
        risk_level = prediction_result.get('risk_level', 'Medium')
        contributing_factors = prediction_result.get('contributing_factors', [])
        
        plan = generate_30_day_plan(risk_level, contributing_factors, input_values)
        
        return jsonify({'plan': plan})
        
    except Exception as e:
        return jsonify({
            'error': 'Plan generation failed',
            'details': str(e)
        }), 500

@app.route('/data-info', methods=['GET'])
def get_data_info():
    """FEATURE 6: Data transparency endpoint"""
    return jsonify({
        'dataset_info': dataset_info,
        'model_info': {
            'algorithm': 'Random Forest Classifier',
            'accuracy': f"{model_accuracy:.1%}",
            'features': 8,
            'training_samples': 614,  # 80% of 768
            'test_samples': 154,      # 20% of 768
            'purpose': 'Educational diabetes risk prediction',
            'limitations': [
                'Based on Pima Indian women data - may not generalize to all populations',
                'Accuracy is approximately 75% - not 100% reliable',
                'Should not replace professional medical diagnosis',
                'Results are probabilities, not definitive diagnoses'
            ]
        },
        'features_explanation': {
            'Pregnancies': 'Number of times pregnant',
            'Glucose': 'Plasma glucose concentration (mg/dL)',
            'BloodPressure': 'Diastolic blood pressure (mmHg)',
            'SkinThickness': 'Triceps skin fold thickness (mm)',
            'Insulin': '2-Hour serum insulin (mu U/ml)',
            'BMI': 'Body mass index (weight in kg/(height in m)^2)',
            'DiabetesPedigreeFunction': 'Diabetes pedigree function (genetic factor)',
            'Age': 'Age in years'
        }
    })
# ========================================
# FEATURE 5: USER JOURNEY FLOW - FRONTEND
# ========================================

@app.route('/')
def home_page():
    """FEATURE 5: Home page with project intro"""
    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Enhanced Disease Risk Prediction System</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            color: #333;
        }
        
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        
        .hero {
            text-align: center;
            padding: 60px 20px;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            margin-bottom: 40px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        }
        
        .hero h1 {
            font-size: 3rem;
            margin-bottom: 20px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        
        .hero p {
            font-size: 1.2rem;
            color: #666;
            margin-bottom: 30px;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
        }
        
        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 30px;
            margin-bottom: 40px;
        }
        
        .feature-card {
            background: rgba(255, 255, 255, 0.95);
            padding: 30px;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }
        
        .feature-card:hover { transform: translateY(-5px); }
        
        .feature-icon {
            font-size: 3rem;
            margin-bottom: 20px;
            display: block;
        }
        
        .feature-card h3 {
            font-size: 1.5rem;
            margin-bottom: 15px;
            color: #333;
        }
        
        .feature-card p {
            color: #666;
            line-height: 1.6;
        }
        
        .cta-button {
            display: inline-block;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 15px 40px;
            border-radius: 50px;
            text-decoration: none;
            font-weight: 600;
            font-size: 1.1rem;
            transition: all 0.3s ease;
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        }
        
        .cta-button:hover {
            transform: translateY(-2px);
            box-shadow: 0 15px 40px rgba(102, 126, 234, 0.4);
        }
        
        .info-section {
            background: rgba(255, 255, 255, 0.95);
            padding: 40px;
            border-radius: 15px;
            margin-top: 40px;
        }
        
        .info-section h2 {
            color: #333;
            margin-bottom: 20px;
            text-align: center;
        }
        
        .info-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }
        
        .info-item {
            padding: 20px;
            background: #f8f9fa;
            border-radius: 10px;
            border-left: 4px solid #667eea;
        }
        
        .info-item h4 {
            color: #333;
            margin-bottom: 10px;
        }
        
        .info-item p {
            color: #666;
            font-size: 0.9rem;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="hero">
            <h1>🏥 Enhanced Disease Risk Prediction</h1>
            <p>AI-powered health assessment with intelligent analysis, personalized recommendations, and comprehensive health insights. Built with advanced machine learning for placement-ready demonstration.</p>
            <a href="/prediction" class="cta-button">🔮 Check Your Health Risk</a>
        </div>
        
        <div class="features">
            <div class="feature-card">
                <span class="feature-icon">🧠</span>
                <h3>Smart Risk Analysis</h3>
                <p>Advanced ML model analyzes your health data and provides detailed explanations of contributing risk factors with medical insights.</p>
            </div>
            
            <div class="feature-card">
                <span class="feature-icon">💬</span>
                <h3>Intelligent Health Assistant</h3>
                <p>Ask questions about your results and get personalized advice. Our AI understands medical context and provides actionable guidance.</p>
            </div>
            
            <div class="feature-card">
                <span class="feature-icon">📅</span>
                <h3>30-Day Personalized Plan</h3>
                <p>Get a customized health improvement plan based on your specific risk factors, with day-by-day guidance and progress tracking.</p>
            </div>
            
            <div class="feature-card">
                <span class="feature-icon">📊</span>
                <h3>Health Score Dashboard</h3>
                <p>Comprehensive health scoring system (0-100) that tracks your overall wellness and identifies areas for improvement.</p>
            </div>
        </div>
        
        <div class="info-section">
            <h2>🔬 About This System</h2>
            <p style="text-align: center; margin-bottom: 30px;">This enhanced disease risk prediction system uses machine learning to assess diabetes risk based on medical indicators. Built for educational purposes and placement demonstrations.</p>
            
            <div class="info-grid">
                <div class="info-item">
                    <h4>🤖 Machine Learning Model</h4>
                    <p>Random Forest Classifier trained on Pima Indians Diabetes Dataset with ~75% accuracy</p>
                </div>
                
                <div class="info-item">
                    <h4>📈 Dataset Information</h4>
                    <p>768 medical records with 8 health indicators from National Institute of Diabetes</p>
                </div>
                
                <div class="info-item">
                    <h4>🎯 Prediction Features</h4>
                    <p>Analyzes glucose, blood pressure, BMI, age, and other medical factors</p>
                </div>
                
                <div class="info-item">
                    <h4>⚠️ Important Disclaimer</h4>
                    <p>For educational purposes only. Not a substitute for professional medical diagnosis</p>
                </div>
            </div>
            
            <div style="text-align: center; margin-top: 30px;">
                <a href="/prediction" class="cta-button">🚀 Start Health Assessment</a>
            </div>
        </div>
    </div>
</body>
</html>
    """)

@app.route('/prediction')
def prediction_page():
    """FEATURE 5: Main prediction page with enhanced UI"""
    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Health Risk Assessment</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #fef2f2 0%, #fce7e7 50%, #fecaca 100%);
            min-height: 100vh;
            color: #374151;
            scroll-behavior: smooth;
        }
        
        .container { max-width: 1400px; margin: 0 auto; padding: 20px; }
        
        .header {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 24px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5rem;
            background: linear-gradient(135deg, #dc2626, #ef4444);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
        }
        
        .main-content {
            display: grid;
            grid-template-columns: 1fr 400px;
            gap: 24px;
        }
        
        .card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            border: 1px solid rgba(239, 68, 68, 0.1);
        }
        
        .form-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 16px;
            margin-bottom: 24px;
        }
        
        .form-group {
            display: flex;
            flex-direction: column;
            gap: 6px;
        }
        
        .form-group label {
            font-weight: 600;
            color: #374151;
            font-size: 14px;
        }
        
        .form-group input {
            padding: 12px 16px;
            border: 2px solid #e5e7eb;
            border-radius: 8px;
            font-size: 14px;
            transition: all 0.2s ease;
            background: white;
        }
        
        .form-group input:focus {
            outline: none;
            border-color: #dc2626;
            box-shadow: 0 0 0 3px rgba(239, 68, 68, 0.1);
        }
        
        .btn {
            padding: 12px 24px;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            font-size: 14px;
            cursor: pointer;
            transition: all 0.2s ease;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #dc2626, #ef4444);
            color: white;
            box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 16px rgba(239, 68, 68, 0.4);
        }
        
        .btn-primary:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }
        
        .results {
            margin-top: 24px;
            padding: 20px;
            border-radius: 12px;
            animation: slideInUp 0.5s ease-out;
        }
        
        @keyframes slideInUp {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .results.low { background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 4px solid #22c55e; }
        .results.medium { background: linear-gradient(135deg, #fffbeb, #fef3c7); border-left: 4px solid #f59e0b; }
        .results.high { background: linear-gradient(135deg, #fef2f2, #fecaca); border-left: 4px solid #ef4444; }
        
        .risk-percentage {
            font-size: 3rem;
            font-weight: 700;
            margin-bottom: 8px;
            animation: countUp 0.8s ease-out;
        }
        
        @keyframes countUp {
            from { opacity: 0; transform: scale(0.8); }
            to { opacity: 1; transform: scale(1); }
        }
        
        .health-score-circle {
            width: 120px;
            height: 120px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            font-weight: bold;
            margin: 20px auto;
            position: relative;
        }
        
        .chat-container {
            height: 500px;
            display: flex;
            flex-direction: column;
        }
        
        .chat-messages {
            flex: 1;
            background: #f9fafb;
            border-radius: 8px;
            padding: 16px;
            margin-bottom: 16px;
            overflow-y: auto;
            border: 1px solid #e5e7eb;
        }
        
        .chat-message {
            margin-bottom: 16px;
            padding: 12px;
            border-radius: 8px;
            max-width: 85%;
        }
        
        .chat-message.user {
            background: #dc2626;
            color: white;
            margin-left: auto;
        }
        
        .chat-message.bot {
            background: white;
            border: 1px solid #e5e7eb;
        }
        
        .chat-input-container {
            display: flex;
            gap: 8px;
        }
        
        .chat-input {
            flex: 1;
            padding: 12px 16px;
            border: 2px solid #e5e7eb;
            border-radius: 8px;
            font-size: 14px;
        }
        
        .loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            border-top-color: white;
            animation: spin 1s ease-in-out infinite;
        }
        
        @keyframes spin { to { transform: rotate(360deg); } }
        
        .factor-list {
            list-style: none;
            padding: 0;
        }
        
        .factor-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 8px 12px;
            margin: 8px 0;
            background: rgba(255, 255, 255, 0.7);
            border-radius: 8px;
            border-left: 4px solid #dc2626;
        }
        
        .factor-item.major { border-left-color: #ef4444; }
        .factor-item.moderate { border-left-color: #f59e0b; }
        .factor-item.low { border-left-color: #22c55e; }
        
        @media (max-width: 768px) {
            .main-content { grid-template-columns: 1fr; }
            .form-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏥 Health Risk Assessment</h1>
            <p>Complete the form below for AI-powered health analysis</p>
        </div>
        
        <div class="main-content">
            <div>
                <!-- Assessment Form -->
                <div class="card">
                    <h2 style="margin-bottom: 20px;">📋 Health Information</h2>
                    <form id="healthForm">
                        <div class="form-grid">
                            <div class="form-group">
                                <label>Pregnancies</label>
                                <input type="number" id="pregnancies" value="0" min="0" max="20">
                            </div>
                            <div class="form-group">
                                <label>Glucose (mg/dL)</label>
                                <input type="number" id="glucose" value="100" min="50" max="400">
                            </div>
                            <div class="form-group">
                                <label>Blood Pressure (mmHg)</label>
                                <input type="number" id="bloodPressure" value="80" min="40" max="200">
                            </div>
                            <div class="form-group">
                                <label>Skin Thickness (mm)</label>
                                <input type="number" id="skinThickness" value="20" min="0" max="100">
                            </div>
                            <div class="form-group">
                                <label>Insulin (mu U/ml)</label>
                                <input type="number" id="insulin" value="80" min="0" max="500">
                            </div>
                            <div class="form-group">
                                <label>BMI</label>
                                <input type="number" id="bmi" value="25" min="10" max="60" step="0.1">
                            </div>
                            <div class="form-group">
                                <label>Diabetes Pedigree Function</label>
                                <input type="number" id="diabetesPedigreeFunction" value="0.5" min="0" max="3" step="0.1">
                            </div>
                            <div class="form-group">
                                <label>Age (years)</label>
                                <input type="number" id="age" value="30" min="18" max="120">
                            </div>
                        </div>
                        
                        <button type="submit" class="btn btn-primary" id="predictBtn">
                            <span id="predictText">🔮 Analyze Health Risk</span>
                            <div id="predictLoading" class="loading" style="display: none;"></div>
                        </button>
                    </form>
                </div>
                
                <!-- Enhanced Results -->
                <div id="results" class="card results" style="display: none;">
                    <h3 style="margin-bottom: 20px;">📊 Your Health Analysis</h3>
                    <div id="risk-display"></div>
                </div>
            </div>
            
            <!-- Right Sidebar -->
            <div>
                <!-- Intelligent Chatbot -->
                <div class="card">
                    <h3 style="margin-bottom: 16px;">🧠 Intelligent Health Assistant</h3>
                    <div class="chat-container">
                        <div class="chat-messages" id="chatMessages">
                            <div class="chat-message bot">
                                <strong>🤖 Health Assistant:</strong><br>
                                Hello! I'm your intelligent health assistant. Complete the assessment above, then ask me:
                                <br><br>
                                • "Why is my risk high?"<br>
                                • "Which value is most dangerous?"<br>
                                • "What should I improve?"<br>
                                • "Give me a 30-day plan"<br>
                                • "Explain my health score"
                            </div>
                        </div>
                        
                        <div class="chat-input-container">
                            <input type="text" id="chatInput" class="chat-input" placeholder="Ask about your health results...">
                            <button onclick="askChatbot()" class="btn btn-primary" id="chatBtn">
                                <span id="chatText">Ask</span>
                                <div id="chatLoading" class="loading" style="display: none;"></div>
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        let lastPrediction = null;
        
        document.getElementById('healthForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const predictBtn = document.getElementById('predictBtn');
            const predictText = document.getElementById('predictText');
            const predictLoading = document.getElementById('predictLoading');
            
            predictBtn.disabled = true;
            predictText.style.display = 'none';
            predictLoading.style.display = 'inline-block';
            
            const formData = {
                pregnancies: document.getElementById('pregnancies').value,
                glucose: document.getElementById('glucose').value,
                bloodPressure: document.getElementById('bloodPressure').value,
                skinThickness: document.getElementById('skinThickness').value,
                insulin: document.getElementById('insulin').value,
                bmi: document.getElementById('bmi').value,
                diabetesPedigreeFunction: document.getElementById('diabetesPedigreeFunction').value,
                age: document.getElementById('age').value
            };
            
            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify(formData)
                });
                
                const result = await response.json();
                
                if (result.error) {
                    throw new Error(result.error + ': ' + result.details.join(', '));
                }
                
                lastPrediction = result;
                displayResults(result);
                
                addChatMessage('bot', `✅ Analysis complete! Your risk is ${result.risk_level} (${result.risk_percentage}%) with a health score of ${result.health_score}/100. Ask me questions about your results!`);
                
                setTimeout(() => {
                    document.getElementById('results').scrollIntoView({
                        behavior: 'smooth',
                        block: 'center'
                    });
                }, 300);
                
            } catch (error) {
                addChatMessage('bot', `❌ Analysis failed: ${error.message}`);
            } finally {
                predictBtn.disabled = false;
                predictText.style.display = 'inline';
                predictLoading.style.display = 'none';
            }
        });
        
        function displayResults(result) {
            const resultsDiv = document.getElementById('results');
            const riskDisplay = document.getElementById('risk-display');
            
            resultsDiv.className = `card results ${result.risk_level.toLowerCase()}`;
            resultsDiv.style.display = 'block';
            
            const riskColor = result.risk_level === 'Low' ? '#22c55e' : 
                             result.risk_level === 'Medium' ? '#f59e0b' : '#ef4444';
            
            let factorsHtml = '';
            if (result.contributing_factors && result.contributing_factors.length > 0) {
                factorsHtml = '<h4 style="margin: 20px 0 10px 0;">🎯 Contributing Factors:</h4><ul class="factor-list">';
                result.contributing_factors.forEach(factor => {
                    factorsHtml += `<li class="factor-item ${factor.impact.toLowerCase()}">
                        <span><strong>${factor.factor}:</strong> ${factor.value} (${factor.status})</span>
                        <span style="font-size: 0.8em; color: #666;">Impact: ${factor.impact}</span>
                    </li>`;
                });
                factorsHtml += '</ul>';
            }
            
            riskDisplay.innerHTML = `
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 20px;">
                    <div>
                        <div class="risk-percentage" style="color: ${riskColor};">
                            ${result.risk_percentage}%
                        </div>
                        <div style="font-size: 1.2rem; font-weight: 600; color: ${riskColor};">
                            ${result.risk_level} Risk
                        </div>
                    </div>
                    <div>
                        <div class="health-score-circle" style="background: conic-gradient(${result.health_score_info.color} ${result.health_score * 3.6}deg, #e5e7eb 0deg);">
                            <div style="background: white; width: 80px; height: 80px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex-direction: column;">
                                <div style="font-size: 1.2rem; font-weight: bold;">${result.health_score}</div>
                                <div style="font-size: 0.7rem; color: #666;">Health Score</div>
                            </div>
                        </div>
                        <div style="text-align: center; color: ${result.health_score_info.color}; font-weight: 600;">
                            ${result.health_score_info.icon} ${result.health_score_info.category}
                        </div>
                    </div>
                </div>
                
                <div style="background: rgba(255,255,255,0.7); padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                    <strong>📝 Summary:</strong> ${result.risk_summary}
                </div>
                
                ${factorsHtml}
                
                <div style="margin-top: 20px; padding: 15px; background: rgba(59, 130, 246, 0.1); border-radius: 8px; border-left: 4px solid #3b82f6;">
                    <strong>🤖 Model Info:</strong> ${result.model_info.model_type} with ${result.model_info.accuracy} accuracy using ${result.model_info.features_used} health indicators
                </div>
            `;
        }
        
        async function askChatbot() {
            const chatInput = document.getElementById('chatInput');
            const question = chatInput.value.trim();
            if (!question) return;
            
            const chatBtn = document.getElementById('chatBtn');
            const chatText = document.getElementById('chatText');
            const chatLoading = document.getElementById('chatLoading');
            
            chatBtn.disabled = true;
            chatText.style.display = 'none';
            chatLoading.style.display = 'inline-block';
            
            addChatMessage('user', question);
            chatInput.value = '';
            
            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        user_question: question,
                        latest_prediction: lastPrediction
                    })
                });
                
                const result = await response.json();
                addChatMessage('bot', result.reply);
                
            } catch (error) {
                addChatMessage('bot', `❌ Sorry, I encountered an error: ${error.message}`);
            } finally {
                chatBtn.disabled = false;
                chatText.style.display = 'inline';
                chatLoading.style.display = 'none';
            }
        }
        
        function addChatMessage(type, message) {
            const chatMessages = document.getElementById('chatMessages');
            const messageDiv = document.createElement('div');
            messageDiv.className = `chat-message ${type}`;
            
            if (type === 'user') {
                messageDiv.innerHTML = `<strong>You:</strong><br>${message}`;
            } else {
                messageDiv.innerHTML = `<strong>🤖 Health Assistant:</strong><br>${message.replace(/\\n/g, '<br>')}`;
            }
            
            chatMessages.appendChild(messageDiv);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }
        
        document.getElementById('chatInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') askChatbot();
        });
    </script>
</body>
</html>
    """)

@app.route('/assistant')
def assistant_page():
    """FEATURE 5: Dedicated assistant page"""
    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Health Assistant & Plans</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container { max-width: 1200px; margin: 0 auto; }
        .card {
            background: white;
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            margin-bottom: 24px;
        }
        .btn {
            background: linear-gradient(135deg, #3b82f6, #1d4ed8);
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 600;
        }
        .btn:hover { transform: translateY(-2px); }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <h1>🤖 Health Assistant & Personalized Plans</h1>
            <p>Get your personalized 30-day health plan and chat with our intelligent assistant.</p>
            <br>
            <button class="btn" onclick="location.href='/prediction'">← Back to Assessment</button>
            <button class="btn" onclick="getPlan()">📅 Get My 30-Day Plan</button>
        </div>
        
        <div class="card">
            <h2>📋 Your Personalized Health Plan</h2>
            <div id="planContent">Complete a health assessment first to get your personalized plan.</div>
        </div>
    </div>
    
    <script>
        async function getPlan() {
            try {
                const response = await fetch('/health-plan', { method: 'POST' });
                const result = await response.json();
                
                if (result.error) {
                    document.getElementById('planContent').innerHTML = `<p style="color: #ef4444;">${result.error}</p>`;
                } else {
                    document.getElementById('planContent').innerHTML = `<pre style="white-space: pre-wrap; line-height: 1.6;">${result.plan}</pre>`;
                }
            } catch (error) {
                document.getElementById('planContent').innerHTML = `<p style="color: #ef4444;">Error: ${error.message}</p>`;
            }
        }
    </script>
</body>
</html>
    """)

# ========================================
# APPLICATION INITIALIZATION
# ========================================

if __name__ == '__main__':
    print("🚀 ENHANCED DISEASE RISK PREDICTION SYSTEM")
    print("=" * 60)
    print("🎯 PLACEMENT-READY ML PROJECT WITH INTELLIGENT FEATURES")
    print("=" * 60)
    print("✅ FEATURE 1: Smart Risk Explanation")
    print("✅ FEATURE 2: Intelligent Chatbot (Core)")
    print("✅ FEATURE 3: 30-Day Personalized Plan")
    print("✅ FEATURE 4: Health Score Dashboard")
    print("✅ FEATURE 5: User Journey Flow")
    print("✅ FEATURE 6: Data Transparency (Viva Boost)")
    print("✅ FEATURE 7: Error-Proofing")
    print("=" * 60)
    
    # Load enhanced model
    load_enhanced_model()
    
    print(f"\n🌐 Starting Enhanced Flask Server...")
    print(f"📱 Home Page: http://localhost:5000")
    print(f"🔮 Prediction: http://localhost:5000/prediction")
    print(f"🤖 Assistant: http://localhost:5000/assistant")
    print(f"📊 Data Info: http://localhost:5000/data-info")
    print(f"🛑 Press Ctrl+C to stop")
    
    app.run(host='0.0.0.0', port=5000, debug=True)