5e"
    elif score >= 60:
        meaning = "Needs Attention"
        color = "#f59e0b"
    else:
        meaning = "High Risk"
        color = "#ef4444"
    
    return {
        'score': round(score),
        'meaning': meaning,
        'color': color,
        'deductions': deductions
    }t(user_data.get('age', 30))
    if age > 65:
        deduction = min(10, (age - 65) / 2)
        score -= deduction
        deductions.append(f"Advanced age: -{deduction:.0f} points")
    elif age > 45:
        deduction = min(5, (age - 45) / 4)
        score -= deduction
        deductions.append(f"Age factor: -{deduction:.0f} points")
    
    score = max(0, min(100, score))  # Ensure score is between 0-100
    
    # Determine score meaning
    if score >= 80:
        meaning = "Healthy"
        color = "#22c5
    
    if bmi > 30:
        deduction = min(15, (bmi - 30) * 2)
        score -= deduction
        deductions.append(f"Obesity: -{deduction:.0f} points")
    elif bmi > 25:
        deduction = min(8, (bmi - 25) * 1.5)
        score -= deduction
        deductions.append(f"Overweight: -{deduction:.0f} points")
    elif bmi < 18.5:
        deduction = min(10, (18.5 - bmi) * 2)
        score -= deduction
        deductions.append(f"Underweight: -{deduction:.0f} points")
    
    # Age scoring
    age = floabp - 90) / 2)
        score -= deduction
        deductions.append(f"High blood pressure: -{deduction:.0f} points")
    elif bp > 80:
        deduction = min(8, (bp - 80) / 2)
        score -= deduction
        deductions.append(f"Elevated blood pressure: -{deduction:.0f} points")
    
    # BMI scoring
    try:
        height = float(user_data.get('height', 170)) / 100
        weight = float(user_data.get('weight', 70))
        bmi = weight / (height ** 2)
    except:
        bmi = float(user_data.get('bmi', 25))cose = float(user_data.get('glucose', 100))
    if glucose > 126:
        deduction = min(25, (glucose - 126) / 4)
        score -= deduction
        deductions.append(f"High glucose: -{deduction:.0f} points")
    elif glucose > 100:
        deduction = min(10, (glucose - 100) / 3)
        score -= deduction
        deductions.append(f"Elevated glucose: -{deduction:.0f} points")
    
    # Blood Pressure scoring
    bp = float(user_data.get('bloodPressure', 80))
    if bp > 90:
        deduction = min(20, (tor'].lower()}, {factors[1]['status'].lower()} {factors[1]['factor'].lower()}, and {factors[2]['status'].lower()} {factors[2]['factor'].lower()}."

# ========================================
# FEATURE 4: HEALTH SCORE DASHBOARD
# ========================================

def calculate_health_score(user_data):
    """
    Calculate Health Score (0-100) based on health parameters
    Start from 100 and deduct points for abnormal values
    """
    score = 100
    deductions = []
    
    # Glucose scoring
    gluen(factors) == 1:
        return f"Your risk is {risk_level.lower()} mainly due to {factors[0]['status'].lower()} {factors[0]['factor'].lower()}."
    elif len(factors) == 2:
        return f"Your risk is {risk_level.lower()} mainly due to {factors[0]['status'].lower()} {factors[0]['factor'].lower()} and {factors[1]['status'].lower()} {factors[1]['factor'].lower()}."
    else:
        return f"Your risk is {risk_level.lower()} due to multiple factors including {factors[0]['status'].lower()} {factors[0]['fac'normal_range': 'Natural aging factor'
        })
    
    # Sort by impact (Major > Moderate > Minor)
    impact_order = {'Major': 3, 'Moderate': 2, 'Minor': 1}
    factors.sort(key=lambda x: impact_order.get(x['impact'], 0), reverse=True)
    
    return factors[:3]  # Return top 3 factors

def generate_risk_summary(risk_level, factors):
    """Generate plain English risk summary"""
    if not factors:
        return f"Your risk is {risk_level.lower()} with no major concerning factors identified."
    
    if l      })
    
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
            resholds['bmi']['high']:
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
  actors.append({
            'factor': 'Blood Pressure',
            'value': bp,
            'status': 'Elevated',
            'impact': 'Moderate',
            'normal_range': f"< {thresholds['bloodPressure']['normal']} mmHg"
        })
    
    # Calculate BMI
    try:
        height = float(user_data.get('height', 170)) / 100  # Convert cm to m
        weight = float(user_data.get('weight', 70))
        bmi = weight / (height ** 2)
    except:
        bmi = float(user_data.get('bmi', 25))
    
    if bmi > th     'impact': 'Moderate',
            'normal_range': f"< {thresholds['glucose']['normal']} mg/dL"
        })
    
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
        fctor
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
        against medical thresholds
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
    
    # Analyze each famble import RandomForestClassifier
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
# FEATURE 1: SMART RISK EXPLANATION
# ========================================

def analyze_health_factors(user_data):
    """
    Analyze user health data======
A comprehensive disease risk prediction system with intelligent chatbot,
personalized health plans, and smart risk explanations.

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
from sklearn.ense"""
INTELLIGENT HEALTH ASSISTANT - PLACEMENT READY PROJECT
================================================