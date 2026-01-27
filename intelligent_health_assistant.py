"""
INTELLIGENT HEALTH ASSISTANT - PLACEMENT READY PROJECT
======================================================
A comprehensive disease risk prediction system with intelligent features:
- Smart Risk Explanation
- Intelligent Chatbot
- 30-Day Personalized Plans
- Health Score Dashboard
- Multi-page User Journey
- Data Transparency
- Complete Error Handling

Author: Final Year Student
Purpose: College Placement Ready ML Project
Tech Stack: Flask + Scikit-learn + Rule-based AI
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
latest_user_data = None
latest_prediction = None

# ========================================
# ML MODEL SETUP
# ========================================

def load_and_train_model():
    """Load diabetes dataset and train Random Forest model"""
    global model, scaler, model_accuracy
    
    print("🤖 Loading and training ML model...")
    
    try:
        # Try to load existing model
        if os.path.exists('model.pkl') and os.path.exists('scaler.pkl'):
            model = joblib.load('model.pkl')
            scaler = joblib.load('scaler.pkl')
            model_accuracy = 0.75  # Approximate accuracy
            print("✅ Existing model loaded")
            return True
    except:
        pass
    
    # Load diabetes dataset
    df = pd.read_csv('data/diabetes.csv')
    
    # Prepare features and target
    X = df.drop('Outcome', axis=1)
    y = df['Outcome']
    
    # Handle missing values (replace 0s with median for certain columns)
    columns_to_fix = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
    for col in columns_to_fix:
        if col in X.columns:
            X[col] = X[col].replace(0, X[col].median())
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    
    # Calculate accuracy
    y_pred = model.predict(X_test_scaled)
    model_accuracy = accuracy_score(y_test, y_pred)
    
    print(f"✅ Model trained with {model_accuracy:.2%} accuracy")
    
    # Save model
    joblib.dump(model, 'model.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    
    return True
# ========================================
# FEATURE 1: SMART RISK EXPLANATION
# ========================================

def analyze_health_factors(user_data):
    """
    Analyze user health data against medical thresholds
    Returns contributing factors with impact levels
    """
    factors = []
    
    # Medical thresholds (based on standard medical guidelines)
    thresholds = {
        'glucose': {'normal': 100, 'high': 126},
        'bloodPressure': {'normal': 80, 'high': 90},
        'bmi': {'normal': 25, 'high': 30},
        'age': {'normal': 45, 'high': 65},
        'insulin': {'normal': 100, 'high': 200},
        'skinThickness': {'normal': 25, 'high': 35}
    }
    
    # Analyze glucose
    glucose = float(user_data.get('glucose', 100))
    if glucose > thresholds['glucose']['high']:
        factors.append({
            'factor': 'Glucose',
            'value': glucose,
            'status': 'High',
            'impact': 'Major',
            'normal_range': f"< {thresholds['glucose']['normal']} mg/dL"
        })
    elif glucose > thresholds['glucose']['normal']:
        factors.append({
            'factor': 'Glucose',
            'value': glucose,
            'status': 'Elevated',
            'impact': 'Moderate',
            'normal_range': f"< {thresholds['glucose']['normal']} mg/dL"
        })
    
    # Analyze blood pressure
    bp = float(user_data.get('bloodPressure', 80))
    if bp > thresholds['bloodPressure']['high']:
        factors.append({
            'factor': 'Blood Pressure',
            'value': bp,
            'status': 'High',
            'impact': 'Major',
            'normal_range': f"< {thresholds['bloodPressure']['normal']} mmHg"
        })
    elif bp > thresholds['bloodPressure']['normal']:
        factors.append({
            'factor': 'Blood Pressure',
            'value': bp,
            'status': 'Elevated',
            'impact': 'Moderate',
            'normal_range': f"< {thresholds['bloodPressure']['normal']} mmHg"
        })
    
    # Analyze BMI
    try:
        height = float(user_data.get('height', 170)) / 100  # Convert cm to m
        weight = float(user_data.get('weight', 70))
        bmi = weight / (height ** 2)
    except:
        bmi = float(user_data.get('bmi', 25))
    
    if bmi > thresholds['bmi']['high']:
        factors.append({
            'factor': 'BMI',
            'value': round(bmi, 1),
            'status': 'High',
            'impact': 'Major',
            'normal_range': f"< {thresholds['bmi']['normal']}"
        })
    elif bmi > thresholds['bmi']['normal']:
        factors.append({
            'factor': 'BMI',
            'value': round(bmi, 1),
            'status': 'Elevated',
            'impact': 'Moderate',
            'normal_range': f"< {thresholds['bmi']['normal']}"
        })
    
    # Analyze age
    age = float(user_data.get('age', 30))
    if age > thresholds['age']['high']:
        factors.append({
            'factor': 'Age',
            'value': age,
            'status': 'High Risk',
            'impact': 'Moderate',
            'normal_range': 'Natural aging factor'
        })
    elif age > thresholds['age']['normal']:
        factors.append({
            'factor': 'Age',
            'value': age,
            'status': 'Moderate Risk',
            'impact': 'Minor',
            'normal_range': 'Natural aging factor'
        })
    
    # Sort by impact (Major > Moderate > Minor)
    impact_order = {'Major': 3, 'Moderate': 2, 'Minor': 1}
    factors.sort(key=lambda x: impact_order.get(x['impact'], 0), reverse=True)
    
    return factors[:3]  # Return top 3 factors

def generate_risk_summary(risk_level, factors):
    """Generate plain English risk summary"""
    if not factors:
        return f"Your risk is {risk_level.lower()} with no major concerning factors identified."
    
    if len(factors) == 1:
        return f"Your risk is {risk_level.lower()} mainly due to {factors[0]['status'].lower()} {factors[0]['factor'].lower()}."
    elif len(factors) == 2:
        return f"Your risk is {risk_level.lower()} mainly due to {factors[0]['status'].lower()} {factors[0]['factor'].lower()} and {factors[1]['status'].lower()} {factors[1]['factor'].lower()}."
    else:
        return f"Your risk is {risk_level.lower()} due to multiple factors including {factors[0]['status'].lower()} {factors[0]['factor'].lower()}, {factors[1]['status'].lower()} {factors[1]['factor'].lower()}, and {factors[2]['status'].lower()} {factors[2]['factor'].lower()}."
# ========================================
# FEATURE 2: INTELLIGENT CHATBOT (CORE)
# ========================================

def intelligent_chatbot(user_question, user_data, prediction_result):
    """
    Rule-based intelligent chatbot with intent matching
    Supports WHY-based and HOW-to-improve questions
    """
    question = user_question.lower().strip()
    
    # Extract key information
    risk_level = prediction_result.get('risk_level', 'Medium')
    risk_percentage = prediction_result.get('risk_percentage', 50)
    factors = prediction_result.get('contributing_factors', [])
    
    # Intent matching with keyword detection
    
    # WHY-based questions
    if any(word in question for word in ['why', 'reason', 'cause', 'because']):
        if 'high' in question or 'bad' in question:
            if risk_level == 'High':
                if factors:
                    main_factor = factors[0]
                    return f"Your risk is high ({risk_percentage}%) primarily because of your {main_factor['status'].lower()} {main_factor['factor'].lower()} ({main_factor['value']}). Normal range is {main_factor['normal_range']}. This significantly increases your diabetes risk."
                else:
                    return f"Your risk is high ({risk_percentage}%) due to a combination of factors that our model identified as concerning for diabetes development."
            else:
                return f"Actually, your risk is {risk_level.lower()} ({risk_percentage}%), which is not high. Your health parameters are mostly within acceptable ranges."
        
        elif 'low' in question:
            if risk_level == 'Low':
                return f"Your risk is low ({risk_percentage}%) because most of your health parameters are within normal ranges. Keep maintaining your healthy lifestyle!"
            else:
                return f"Your risk is actually {risk_level.lower()} ({risk_percentage}%), not low. There are some factors that need attention."
    
    # WHICH value questions
    elif any(word in question for word in ['which', 'what', 'dangerous', 'worst', 'main']):
        if factors:
            main_factor = factors[0]
            return f"Your most concerning value is {main_factor['factor']} at {main_factor['value']} (normal: {main_factor['normal_range']}). This has a {main_factor['impact'].lower()} impact on your diabetes risk."
        else:
            return "No specific values are in the dangerous range. Your health parameters are generally acceptable."
    
    # BP-specific questions
    elif any(word in question for word in ['bp', 'blood pressure', 'pressure']):
        bp = float(user_data.get('bloodPressure', 80))
        bp_factor = next((f for f in factors if f['factor'] == 'Blood Pressure'), None)
        
        if bp_factor:
            return f"Yes, your blood pressure ({bp} mmHg) is {bp_factor['status'].lower()} and has a {bp_factor['impact'].lower()} impact on your risk. Normal is < 80 mmHg. High BP damages blood vessels and increases diabetes risk."
        else:
            return f"Your blood pressure ({bp} mmHg) is within normal range and not contributing significantly to your risk."
    
    # Glucose/Sugar questions
    elif any(word in question for word in ['glucose', 'sugar', 'blood sugar']):
        glucose = float(user_data.get('glucose', 100))
        glucose_factor = next((f for f in factors if f['factor'] == 'Glucose'), None)
        
        if glucose_factor:
            return f"Your blood glucose ({glucose} mg/dL) is {glucose_factor['status'].lower()} and is the {glucose_factor['impact'].lower()} contributor to your risk. Normal is < 100 mg/dL. High glucose directly indicates diabetes risk."
        else:
            return f"Your blood glucose ({glucose} mg/dL) is within normal range and not a major concern."
    
    # BMI/Weight questions
    elif any(word in question for word in ['bmi', 'weight', 'obesity', 'overweight']):
        try:
            height = float(user_data.get('height', 170)) / 100
            weight = float(user_data.get('weight', 70))
            bmi = weight / (height ** 2)
        except:
            bmi = float(user_data.get('bmi', 25))
        
        bmi_factor = next((f for f in factors if f['factor'] == 'BMI'), None)
        
        if bmi_factor:
            return f"Your BMI ({bmi:.1f}) is {bmi_factor['status'].lower()} and contributes to your risk. Normal BMI is < 25. Excess weight increases insulin resistance and diabetes risk."
        else:
            return f"Your BMI ({bmi:.1f}) is within healthy range and not contributing to your risk."
    
    # HOW-to-improve questions
    elif any(word in question for word in ['improve', 'reduce', 'lower', 'better', 'fix', 'help']):
        suggestions = []
        
        for factor in factors:
            if factor['factor'] == 'Glucose':
                suggestions.append("🍎 Reduce sugar intake, eat more fiber, choose complex carbs")
            elif factor['factor'] == 'Blood Pressure':
                suggestions.append("🚶 Walk 30 min daily, reduce salt, manage stress")
            elif factor['factor'] == 'BMI':
                suggestions.append("⚖️ Control portions, increase physical activity, eat lean proteins")
        
        if suggestions:
            return f"To improve your health: " + "; ".join(suggestions) + ". Focus on the most impactful changes first."
        else:
            return "Keep maintaining your current healthy lifestyle! Regular exercise, balanced diet, and routine check-ups."
    
    # What happens if questions
    elif 'what happens' in question or 'if i' in question:
        if 'reduce sugar' in question or 'lower glucose' in question:
            return "If you reduce sugar intake, your blood glucose levels will improve within 2-4 weeks. This directly lowers your diabetes risk and can improve your overall health score significantly."
        elif 'exercise' in question or 'walk' in question:
            return "Regular exercise improves insulin sensitivity, lowers blood pressure, and helps with weight management. You could see improvements in 4-6 weeks with consistent activity."
        elif 'lose weight' in question:
            return "Weight loss improves insulin sensitivity, reduces blood pressure, and lowers diabetes risk. Even 5-10% weight loss can make a significant difference."
    
    # Advice/condition questions
    elif any(word in question for word in ['advice', 'condition', 'recommend', 'suggest']):
        if risk_level == 'High':
            return f"With high risk ({risk_percentage}%), I recommend: 1) See a doctor within 2 weeks, 2) Start daily glucose monitoring, 3) Begin immediate lifestyle changes focusing on your main risk factors."
        elif risk_level == 'Medium':
            return f"With moderate risk ({risk_percentage}%), focus on: 1) Regular health check-ups, 2) Lifestyle modifications, 3) Monitor your key risk factors monthly."
        else:
            return f"With low risk ({risk_percentage}%), maintain your healthy habits: 1) Regular exercise, 2) Balanced diet, 3) Annual health screenings."
    
    # Default helpful response
    else:
        return f"I can help explain your {risk_level.lower()} risk ({risk_percentage}%). Ask me: 'Why is my risk high?', 'Which value is dangerous?', 'How can I improve?', or 'What happens if I reduce sugar?'"
# ========================================
# FEATURE 3: 30-DAY PERSONALIZED PLAN
# ========================================

def generate_30_day_plan(user_data, factors):
    """
    Generate structured 30-day personalized health plan
    Based on user's specific risk factors
    """
    plan = {
        'days_1_10': {'title': 'Foundation Phase', 'focus': 'Assessment & Awareness', 'activities': []},
        'days_11_20': {'title': 'Improvement Phase', 'focus': 'Active Changes', 'activities': []},
        'days_21_30': {'title': 'Stabilization Phase', 'focus': 'Habit Formation', 'activities': []}
    }
    
    # Analing = "High Risk"
        color = "#ef4444"
        advice = "Multiple health concerns detected. Consider medical consultation."
    
    return {
        'score': round(score),
        'meaning': meaning,
        'color': color,
        'advice': advice,
        'deductions': deductions
    }tion
        deductions.append(f"Age factor: -{deduction:.0f} points")
    
    score = max(0, min(100, score))  # Ensure score is between 0-100
    
    # Determine score meaning
    if score >= 80:
        meaning = "Healthy"
        color = "#22c55e"
        advice = "Excellent! Keep maintaining your healthy lifestyle."
    elif score >= 60:
        meaning = "Needs Attention"
        color = "#f59e0b"
        advice = "Some health factors need improvement. Focus on the key areas."
    else:
        meanppend(f"Overweight: -{deduction:.0f} points")
    elif bmi < 18.5:
        deduction = min(10, (18.5 - bmi) * 2)
        score -= deduction
        deductions.append(f"Underweight: -{deduction:.0f} points")
    
    # Age scoring
    age = float(user_data.get('age', 30))
    if age > 65:
        deduction = min(10, (age - 65) / 2)
        score -= deduction
        deductions.append(f"Advanced age: -{deduction:.0f} points")
    elif age > 45:
        deduction = min(5, (age - 45) / 4)
        score -= deducints")
    
    # BMI scoring
    try:
        height = float(user_data.get('height', 170)) / 100
        weight = float(user_data.get('weight', 70))
        bmi = weight / (height ** 2)
    except:
        bmi = float(user_data.get('bmi', 25))
    
    if bmi > 30:
        deduction = min(15, (bmi - 30) * 2)
        score -= deduction
        deductions.append(f"Obesity: -{deduction:.0f} points")
    elif bmi > 25:
        deduction = min(8, (bmi - 25) * 1.5)
        score -= deduction
        deductions.a - 100) / 3)
        score -= deduction
        deductions.append(f"Elevated glucose: -{deduction:.0f} points")
    
    # Blood Pressure scoring
    bp = float(user_data.get('bloodPressure', 80))
    if bp > 90:
        deduction = min(20, (bp - 90) / 2)
        score -= deduction
        deductions.append(f"High blood pressure: -{deduction:.0f} points")
    elif bp > 80:
        deduction = min(8, (bp - 80) / 2)
        score -= deduction
        deductions.append(f"Elevated blood pressure: -{deduction:.0f} po

def calculate_health_score(user_data):
    """
    Calculate Health Score (0-100) based on health parameters
    Start from 100 and deduct points for abnormal values
    """
    score = 100
    deductions = []
    
    # Glucose scoring
    glucose = float(user_data.get('glucose', 100))
    if glucose > 126:
        deduction = min(25, (glucose - 126) / 4)
        score -= deduction
        deductions.append(f"High glucose: -{deduction:.0f} points")
    elif glucose > 100:
        deduction = min(10, (glucose group",
            "📅 Plan for maintaining healthy habits"
        ])
    
    # Add general wellness activities for all phases
    for phase in plan.values():
        phase['activities'].extend([
            "💤 Maintain consistent sleep schedule",
            "🚭 Avoid smoking and limit alcohol",
            "👥 Stay connected with family and friends"
        ])
    
    return plan

# ========================================
# FEATURE 4: HEALTH SCORE DASHBOARD
# ========================================_bp_issue:
        plan['days_21_30']['activities'].extend([
            "📊 Analyze BP patterns and triggers",
            "🧘 Establish permanent stress management routine",
            "🏃 Create sustainable exercise schedule",
            "👨‍⚕️ Discuss results with doctor"
        ])
    
    if has_bmi_issue:
        plan['days_21_30']['activities'].extend([
            "📈 Evaluate weight loss progress",
            "🎯 Set realistic long-term weight goals",
            "👥 Find workout buddy or supportks with water/tea",
            "🍽️ Practice mindful eating (eat slowly)",
            "📏 Measure body measurements weekly"
        ])
    
    # Days 21-30: Stabilization Phase
    if has_glucose_issue:
        plan['days_21_30']['activities'].extend([
            "📈 Review glucose trends and patterns",
            "👨‍⚕️ Schedule follow-up with healthcare provider",
            "🎯 Set long-term glucose management goals",
            "📚 Join diabetes prevention program if needed"
        ])
    
    if hass, avocado) in diet"
        ])
    
    if has_bp_issue:
        plan['days_11_20']['activities'].extend([
            "🚴 Increase cardio to 45 minutes, 5x/week",
            "🍌 Eat potassium-rich foods (bananas, spinach)",
            "😴 Maintain 7-8 hours of quality sleep",
            "📱 Use stress management apps or techniques"
        ])
    
    if has_bmi_issue:
        plan['days_11_20']['activities'].extend([
            "💪 Add strength training 3x/week",
            "🥤 Replace high-calorie drinf daily at same time",
            "📝 Keep a food diary with portions",
            "💧 Drink 8 glasses of water daily",
            "🍽️ Use smaller plates to control portions"
        ])
    
    # Days 11-20: Improvement Phase
    if has_glucose_issue:
        plan['days_11_20']['activities'].extend([
            "🏃 Add 30 minutes of moderate exercise daily",
            "🌾 Replace refined grains with whole grains",
            "⏰ Eat meals at consistent times",
            "🥜 Include healthy fats (nut"📚 Learn about glycemic index of foods",
            "🥗 Start eating 5 servings of vegetables daily"
        ])
    
    if has_bp_issue:
        plan['days_1_10']['activities'].extend([
            "🩺 Monitor blood pressure daily",
            "🧂 Reduce sodium intake to <1500mg/day",
            "🚶 Begin 15-minute walks after meals",
            "🧘 Practice 10 minutes of deep breathing daily"
        ])
    
    if has_bmi_issue:
        plan['days_1_10']['activities'].extend([
            "⚖️ Weigh yourselyze main risk factors and create targeted plans
    has_glucose_issue = any(f['factor'] == 'Glucose' for f in factors)
    has_bp_issue = any(f['factor'] == 'Blood Pressure' for f in factors)
    has_bmi_issue = any(f['factor'] == 'BMI' for f in factors)
    
    # Days 1-10: Foundation Phase
    if has_glucose_issue:
        plan['days_1_10']['activities'].extend([
            "📊 Track blood sugar levels daily (morning & evening)",
            "🍎 Eliminate sugary drinks and processed foods",
            