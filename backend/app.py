"""
Disease Risk Prediction - Flask Backend API
===========================================
REST API for disease risk prediction using trained ML models
Extended with Health Chatbot, 30-Day Plan, and Risk Explanation Features
Author: Senior ML Engineer
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend integration

# Global variables for model and scaler
model = None
scaler = None
feature_columns = None
model_metadata = None

# Store latest prediction data for chatbot context
latest_prediction_data = None

# ========================================
# MODEL LOADING
# ========================================

def load_model_and_scaler():
    """
    Load trained model and scaler from disk
    """
    global model, scaler, feature_columns, model_metadata
    
    try:
        print("Loading trained model and scaler...")
        
        # Load the trained model
        model = joblib.load('model.pkl')
        print(f"Model loaded: {type(model).__name__}")
        
        # Load the scaler
        scaler = joblib.load('scaler.pkl')
        print(f"Scaler loaded: {type(scaler).__name__}")
        
        # Load metadata if available
        try:
            model_metadata = joblib.load('model_metadata.pkl')
            print(f"Metadata loaded: {model_metadata}")
        except:
            model_metadata = {'model_type': 'Unknown', 'feature_columns': list(range(8))}
            print("Metadata not found, using defaults")
        
        # Define feature columns (based on diabetes dataset)
        feature_columns = [
            'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 
            'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'
        ]
        
        print(f"Feature columns: {feature_columns}")
        print("Model and scaler loaded successfully!")
        
        return True
        
    except Exception as e:
        print(f"Error loading model/scaler: {e}")
        return False

# ========================================
# INPUT VALIDATION
# ========================================

def validate_input_data(data):
    """
    Validate and sanitize input data
    """
    errors = []
    
    # Check required fields
    required_fields = [
        'age', 'gender', 'height', 'weight', 'bloodPressure', 
        'bloodSugar', 'cholesterol', 'heartRate', 'temperature', 
        'oxygenSaturation', 'smoking', 'alcohol', 'exercise', 
        'familyHistory', 'symptoms'
    ]
    
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing required field: {field}")
    
    # Validate numeric fields
    numeric_fields = {
        'age': (0, 120),
        'height': (50, 250),
        'weight': (20, 300),
        'bloodPressure': (60, 200),
        'bloodSugar': (50, 500),
        'cholesterol': (100, 400),
        'heartRate': (40, 200),
        'temperature': (95.0, 104.0),
        'oxygenSaturation': (70, 100)
    }
    
    for field, (min_val, max_val) in numeric_fields.items():
        if field in data:
            try:
                value = float(data[field])
                if not (min_val <= value <= max_val):
                    errors.append(f"{field} must be between {min_val} and {max_val}")
            except (ValueError, TypeError):
                errors.append(f"{field} must be a valid number")
    
    # Validate categorical fields
    categorical_fields = {
        'gender': ['male', 'female', 'other'],
        'smoking': ['never', 'former', 'current'],
        'alcohol': ['none', 'occasional', 'moderate', 'heavy'],
        'exercise': ['none', 'light', 'moderate', 'frequent', 'regular'],
        'familyHistory': ['none', 'diabetes', 'cardiovascular', 'multiple']
    }
    
    for field, valid_values in categorical_fields.items():
        if field in data and data[field] not in valid_values:
            errors.append(f"{field} must be one of: {valid_values}")
    
    return errors

# ========================================
# SMART RISK EXPLANATION + HEALTH SCORE HELPERS
# ========================================

def build_contributing_factors(user_data):
    """Compare inputs to medical thresholds and flag top factors"""
    factors = []

    glucose = float(user_data.get('bloodSugar', 0) or 0)
    bp = float(user_data.get('bloodPressure', 0) or 0)
    cholesterol = float(user_data.get('cholesterol', 0) or 0)
    height_m = (float(user_data.get('height', 0) or 0) / 100) if user_data.get('height') else 0
    weight = float(user_data.get('weight', 0) or 0)
    bmi = round(weight / (height_m ** 2), 1) if height_m > 0 else 0

    def add_factor(name, value, normal_max, borderline_max, unit):
        if value <= 0:
            return
        if value > normal_max:
            status = "High"
            impact = "Major" if value > borderline_max else "Moderate"
        elif value > borderline_max:
            status = "Borderline"
            impact = "Moderate"
        else:
            status = "Normal"
            impact = "Minor"
        factors.append({
            "factor": name,
            "status": status,
            "impact": impact,
            "value": f"{value} {unit}".strip()
        })

    add_factor("Glucose", glucose, 126, 99, "mg/dL")
    add_factor("Blood Pressure", bp, 140, 120, "mmHg")
    add_factor("BMI", bmi, 30, 25, "")
    add_factor("Cholesterol", cholesterol, 240, 200, "mg/dL")

    # Lifestyle factors
    if user_data.get('smoking') == 'current':
        factors.append({"factor": "Smoking", "status": "High", "impact": "Major", "value": "Current smoker"})
    if user_data.get('exercise') in ['none', 'light']:
        factors.append({"factor": "Exercise", "status": "Low", "impact": "Moderate", "value": user_data.get('exercise', '')})
    if user_data.get('familyHistory') in ['diabetes', 'cardiovascular', 'multiple']:
        factors.append({"factor": "Family History", "status": "Present", "impact": "Moderate", "value": user_data.get('familyHistory')})

    # Sort by impact to surface top issues
    impact_rank = {"Major": 3, "Moderate": 2, "Minor": 1}
    factors_sorted = sorted(factors, key=lambda f: impact_rank.get(f["impact"], 0), reverse=True)
    return factors_sorted[:3]  # top 2–3 factors


def generate_risk_summary(risk_percentage, factors):
    """Plain-English summary explaining the main reasons"""
    if not factors:
        return f"Your estimated risk is {risk_percentage:.1f}%. Most inputs look within normal ranges."

    main_causes = ", ".join([f["factor"] for f in factors[:3]])
    severity = "high" if risk_percentage >= 70 else "moderate" if risk_percentage >= 40 else "low"
    return f"Your risk is {severity} mainly due to {main_causes}."


def calculate_health_score(user_data):
    """Start from 100 and deduct points for abnormal values"""
    score = 100

    glucose = float(user_data.get('bloodSugar', 0) or 0)
    bp = float(user_data.get('bloodPressure', 0) or 0)
    cholesterol = float(user_data.get('cholesterol', 0) or 0)
    height_m = (float(user_data.get('height', 0) or 0) / 100) if user_data.get('height') else 0
    weight = float(user_data.get('weight', 0) or 0)
    bmi = weight / (height_m ** 2) if height_m > 0 else 0

    if glucose > 126:
        score -= 20
    elif glucose >= 100:
        score -= 10

    if bp > 140:
        score -= 20
    elif bp >= 130:
        score -= 10

    if bmi >= 30:
        score -= 15
    elif bmi >= 25:
        score -= 8

    if cholesterol >= 240:
        score -= 10
    elif cholesterol >= 200:
        score -= 5

    if user_data.get('smoking') == 'current':
        score -= 10
    if user_data.get('exercise') == 'none':
        score -= 10
    elif user_data.get('exercise') == 'light':
        score -= 5

    if user_data.get('familyHistory') in ['diabetes', 'cardiovascular', 'multiple']:
        score -= 8

    age = float(user_data.get('age', 0) or 0)
    if age >= 60:
        score -= 8
    elif age >= 45:
        score -= 4

    return max(0, min(100, int(round(score))))


def health_score_meaning(score):
    """Return category and short meaning"""
    if score >= 80:
        return {"category": "Healthy", "message": "Great job! Maintain your current habits."}
    if score >= 60:
        return {"category": "Needs Attention", "message": "Some areas need improvement. Focus on small changes."}
    return {"category": "High Risk", "message": "Multiple factors need action. Please consult a clinician."}

# ========================================
# FEATURE ENGINEERING FOR PREDICTION
# ========================================

def preprocess_input_data(data):
    """
    Convert frontend input to ML model features
    """
    try:
        # Extract and convert numeric values
        age = float(data.get('age', 0))
        height = float(data.get('height', 0))
        weight = float(data.get('weight', 0))
        blood_pressure = float(data.get('bloodPressure', 0))
        blood_sugar = float(data.get('bloodSugar', 0))
        cholesterol = float(data.get('cholesterol', 0))
        heart_rate = float(data.get('heartRate', 0))
        temperature = float(data.get('temperature', 0))
        oxygen_saturation = float(data.get('oxygenSaturation', 0))
        
        # Calculate BMI
        height_m = height / 100  # Convert cm to meters
        bmi = weight / (height_m ** 2) if height_m > 0 else 0
        
        # Categorical encoding
        gender = data.get('gender', 'other')
        smoking = data.get('smoking', 'never')
        alcohol = data.get('alcohol', 'none')
        exercise = data.get('exercise', 'none')
        family_history = data.get('familyHistory', 'none')
        symptoms = data.get('symptoms', [])
        
        # Create features for diabetes prediction (matching training data)
        # Note: We're mapping frontend data to diabetes dataset features
        
        # Pregnancies (0 for males, estimated for females based on age)
        pregnancies = 0 if gender == 'male' else max(0, int(age / 30))
        
        # Glucose (use blood sugar directly)
        glucose = blood_sugar
        
        # BloodPressure (use directly)
        blood_pressure_feature = blood_pressure
        
        # SkinThickness (estimate based on BMI and age)
        skin_thickness = max(0, 20 + (bmi - 25) * 2 + (age - 30) * 0.1)
        
        # Insulin (estimate based on glucose and BMI)
        insulin = max(0, 80 + (glucose - 100) * 0.5 + (bmi - 25) * 2)
        
        # BMI (calculated)
        bmi_feature = bmi
        
        # DiabetesPedigreeFunction (estimate based on family history)
        if family_history == 'none':
            diabetes_pedigree = 0.1
        elif family_history == 'diabetes':
            diabetes_pedigree = 0.8
        elif family_history == 'cardiovascular':
            diabetes_pedigree = 0.5
        else:  # multiple
            diabetes_pedigree = 1.2
        
        # Age (use directly)
        age_feature = age
        
        # Create feature array
        features = np.array([[
            pregnancies, glucose, blood_pressure_feature, skin_thickness,
            insulin, bmi_feature, diabetes_pedigree, age_feature
        ]])
        
        return features
        
    except Exception as e:
        print(f"Error preprocessing input: {e}")
        return None

# ========================================
# RISK LEVEL CALCULATION
# ========================================

def calculate_risk_level(probability):
    """
    Convert probability to risk level
    """
    if probability < 0.3:
        return "Low"
    elif probability < 0.7:
        return "Medium"
    else:
        return "High"

# ========================================
# NEW FEATURE HELPER FUNCTIONS
# ========================================

def analyze_health_values(user_data):
    """
    Analyze user health values against normal ranges
    """
    analysis = {}
    
    # Blood Pressure Analysis
    try:
        bp = user_data.get('bloodPressure', '120/80')
        if '/' in bp:
            systolic, diastolic = map(int, bp.split('/'))
            if systolic > 140 or diastolic > 90:
                analysis['blood_pressure'] = 'High'
            elif systolic >= 120 or diastolic >= 80:
                analysis['blood_pressure'] = 'Elevated'
            else:
                analysis['blood_pressure'] = 'Normal'
    except:
        analysis['blood_pressure'] = 'Unknown'
    
    # Blood Sugar Analysis
    try:
        glucose = float(user_data.get('bloodSugar', 100))
        if glucose > 126:
            analysis['blood_sugar'] = 'High'
        elif glucose >= 100:
            analysis['blood_sugar'] = 'Elevated'
        else:
            analysis['blood_sugar'] = 'Normal'
    except:
        analysis['blood_sugar'] = 'Unknown'
    
    # BMI Analysis
    try:
        height = float(user_data.get('height', 170)) / 100  # Convert cm to m
        weight = float(user_data.get('weight', 70))
        bmi = weight / (height ** 2)
        
        if bmi > 30:
            analysis['bmi'] = 'Obese'
        elif bmi >= 25:
            analysis['bmi'] = 'Overweight'
        elif bmi < 18.5:
            analysis['bmi'] = 'Underweight'
        else:
            analysis['bmi'] = 'Normal'
    except:
        analysis['bmi'] = 'Unknown'
    
    # Cholesterol Analysis
    try:
        cholesterol = float(user_data.get('cholesterol', 200))
        if cholesterol > 240:
            analysis['cholesterol'] = 'High'
        elif cholesterol >= 200:
            analysis['cholesterol'] = 'Elevated'
        else:
            analysis['cholesterol'] = 'Normal'
    except:
        analysis['cholesterol'] = 'Unknown'
    
    return analysis

def generate_chatbot_response(message, user_data, prediction_result):
    """
    Generate accurate, professional chatbot responses based on actual user data
    """
    message_lower = message.lower()

    # New lightweight intent handling using latest prediction + inputs
    contributing_factors = prediction_result.get('contributing_factors', []) if prediction_result else []
    risk_summary = prediction_result.get('risk_summary') if prediction_result else None

    if contributing_factors:
        top_factor = contributing_factors[0]
    else:
        top_factor = None

    def improvement_tip(factor_name):
        tips = {
            "Glucose": "Cut added sugar, choose whole grains, walk 15-20 minutes after meals.",
            "Blood Pressure": "Limit salt, increase fruits/veggies, add daily 20-minute walks, manage stress.",
            "BMI": "Add 150 minutes weekly activity and portion control; target steady weight loss.",
            "Cholesterol": "Reduce fried/processed foods, add oats and healthy fats, walk daily.",
            "Smoking": "Seek support to quit, avoid triggers, consider nicotine replacement with doctor guidance.",
            "Exercise": "Aim for brisk walks 4-5x/week; start with 10 minutes and build up.",
            "Family History": "Stay proactive with screening, balanced diet, and regular activity."
        }
        return tips.get(factor_name, "Focus on balanced meals, regular activity, good sleep, and stress control.")

    if any(word in message_lower for word in ['why', 'reason', 'cause']) and prediction_result:
        if risk_summary:
            return f"{risk_summary} Top drivers: " + ", ".join([f["factor"] for f in contributing_factors])
        return "Your risk is influenced by: " + ", ".join([f["factor"] for f in contributing_factors])

    if any(word in message_lower for word in ['danger', 'bad', 'main']) and top_factor:
        return f"The biggest concern is {top_factor['factor']} ({top_factor.get('status','')}). Addressing this first will lower risk."

    if any(word in message_lower for word in ['how improve', 'reduce', 'lower', 'improve', 'fix']):
        if top_factor:
            return f"To improve {top_factor['factor']}: {improvement_tip(top_factor['factor'])}"
        return "Increase activity, reduce sugar and salt, hydrate well, and get adequate sleep."

    if 'plan' in message_lower or '30' in message_lower:
        return "Complete a prediction to unlock a personalized 30-day plan tailored to your top risk factors."
    
    # Check if we have valid user data (not just empty dict)
    if not user_data or not any(user_data.values()):
        # Provide basic responses even without user data
        if any(word in message_lower for word in ['help', 'what can you do', 'how can you help']):
            return "I'm your health assistant! Here's what I can help you with:\n\n• Explain your health risk assessment results\n• Analyze your blood pressure, blood sugar, and BMI readings\n• Provide personalized health recommendations\n• Explain why certain factors contribute to your risk level\n• Suggest lifestyle improvements based on your health data\n\nTo get personalized responses, please complete the health assessment form first."
        
        if any(word in message_lower for word in ['blood pressure', 'bp', 'hypertension']):
            return "Blood pressure is a key indicator of cardiovascular health. Normal blood pressure is typically below 120/80 mmHg. Elevated levels (120-129) and high blood pressure (130/80 or higher) can increase your risk of heart disease and stroke. For personalized analysis of your blood pressure, please complete the health assessment form with your current readings."
        
        if any(word in message_lower for word in ['blood sugar', 'glucose', 'diabetes']):
            return "Blood sugar levels indicate how your body manages glucose. Normal fasting blood sugar is typically below 100 mg/dL. Levels between 100-125 mg/dL indicate prediabetes, while 126 mg/dL or higher suggests diabetes. For personalized analysis of your blood sugar, please complete the health assessment form with your current readings."
        
        if any(word in message_lower for word in ['bmi', 'weight', 'obesity']):
            return "BMI (Body Mass Index) is a measure of body fat based on height and weight. Normal BMI is 18.5-24.9, 25-29.9 is overweight, and 30+ is obese. Both underweight (<18.5) and high BMI can increase health risks. For personalized BMI analysis, please complete the health assessment form with your height and weight."
        
        if any(word in message_lower for word in ['risk', 'danger', 'concern']):
            return "Health risk assessment considers multiple factors including blood pressure, blood sugar, BMI, age, family history, and lifestyle factors. Each factor contributes differently to your overall risk profile. To get your personalized risk assessment and understand your specific risk factors, please complete the health assessment form."
        
        return "Hello! I'm your health assistant. I can provide information about blood pressure, blood sugar, BMI, and general health risk factors. For personalized insights based on your specific health data, please complete the health assessment form first. Then I can explain your results and provide tailored recommendations. What would you like to know about?"
    
    # Greeting messages
    if any(greeting in message_lower for greeting in ['hello', 'hi', 'hey']):
        return "Hello! I'm here to help you understand your health assessment results. I can provide detailed explanations about your risk levels, blood pressure, blood sugar, BMI, and other health indicators based on your actual data. What would you like to know about your results?"
    
    # Risk level questions - Use actual prediction data with improved logic
    if any(word in message_lower for word in ['risk', 'prediction', 'result']):
        if not prediction_result or 'risk_level' not in prediction_result:
            return "I don't see your risk assessment results yet. Please complete the health assessment form first, and then I'll be able to provide you with a comprehensive analysis of your health risk profile and personalized recommendations."
        
        risk_level = prediction_result.get('risk_level', 'Medium')
        risk_percentage = prediction_result.get('risk_percentage', 50)
        
        # Enhanced risk level logic with doctor-style messaging
        if risk_level == 'Low':
            return f"Excellent! Your comprehensive health assessment shows a Low risk level at {risk_percentage:.1f}%. Your health indicators are within optimal ranges, suggesting good overall cardiovascular health. Continue maintaining your current healthy lifestyle, including regular exercise, balanced nutrition, and routine preventive care. Schedule annual check-ups to monitor your health status."
        elif risk_level == 'Medium':
            return f"Your health assessment indicates a Medium risk level at {risk_percentage:.1f}%. This suggests several health factors require attention and monitoring. I recommend implementing lifestyle modifications including: regular physical activity (150 minutes/week), heart-healthy diet, stress management, and regular medical follow-ups. Consider consulting with your healthcare provider to develop a personalized health improvement plan."
        else:
            return f"Your health assessment shows a High risk level at {risk_percentage:.1f}%. This indicates significant health factors that require immediate medical attention. I strongly recommend scheduling an appointment with your healthcare provider within the next 2 weeks for comprehensive evaluation. Your results suggest elevated cardiovascular risk that needs professional medical management and possibly medication intervention."
    
    # Blood pressure questions - Use actual BP data with professional recommendations
    if 'blood pressure' in message_lower or 'bp' in message_lower:
        try:
            bp_value = float(user_data.get('bloodPressure', 0))
            if bp_value <= 0:
                return "I don't have your blood pressure data available. Please complete the health assessment form with your current blood pressure reading, and I'll provide you with a detailed medical interpretation and recommendations."
            if bp_value >= 140:
                return f"Your blood pressure reading is {bp_value} mmHg, which is classified as Stage 2 Hypertension. This level requires immediate medical evaluation and treatment. Your cardiovascular system is under significant strain, increasing your risk for heart attack, stroke, and kidney damage. I recommend: 1) Schedule appointment with your primary care physician within 1 week, 2) Begin home blood pressure monitoring twice daily, 3) Implement immediate sodium restriction (<1500mg/day), 4) Avoid strenuous exercise until medically cleared, 5) Consider medication therapy as prescribed by your doctor."
            elif bp_value >= 130:
                return f"Your blood pressure is {bp_value} mmHg, classified as Stage 1 Hypertension. This indicates elevated cardiovascular risk that requires medical management. Recommended actions: 1) Consult your healthcare provider for treatment planning, 2) Implement DASH diet (rich in fruits, vegetables, low-fat dairy), 3) Engage in moderate aerobic exercise 30 minutes daily, 4) Limit alcohol consumption to ≤1 drink/day for women, ≤2 for men, 5) Monitor blood pressure weekly and maintain a log for your physician."
            else:
                return f"Your blood pressure is {bp_value} mmHg, which is within the normal/healthy range. This indicates good cardiovascular health and low immediate risk. To maintain optimal blood pressure: 1) Continue regular physical activity (150 minutes moderate exercise weekly), 2) Maintain heart-healthy diet rich in potassium and low in sodium, 3) Manage stress through relaxation techniques, 4) Maintain healthy weight, 5) Limit caffeine and avoid tobacco products, 6) Schedule annual blood pressure screenings with your healthcare provider."
        except:
            return "I'm unable to access your blood pressure data from the assessment. Please ensure you've entered accurate blood pressure measurements in the health form, and I'll provide you with comprehensive medical guidance based on your specific readings."
    
    # Blood sugar questions - Use actual glucose data with professional recommendations
    if 'blood sugar' in message_lower or 'glucose' in message_lower or 'diabetes' in message_lower:
        try:
            glucose_value = float(user_data.get('bloodSugar', 0))
            if glucose_value <= 0:
                return "I don't have your blood glucose data available. Please complete the health assessment form with your current blood sugar reading, and I'll provide you with detailed medical interpretation and management recommendations."
            if glucose_value >= 126:
                return f"Your blood glucose level is {glucose_value} mg/dL, which meets the diagnostic criteria for diabetes. This requires immediate medical evaluation and comprehensive management. Recommended actions: 1) Schedule appointment with your primary care physician or endocrinologist within 1 week, 2) Begin blood glucose monitoring 4 times daily, 3) Implement medical nutrition therapy with registered dietitian, 4) Start structured exercise program (150 minutes/week moderate intensity), 5) Your physician will likely prescribe medication therapy, 6) Attend diabetes education classes for comprehensive self-management training."
            elif glucose_value >= 100:
                return f"Your blood glucose is {glucose_value} mg/dL, classified as prediabetes. This indicates impaired glucose metabolism and significantly increased diabetes risk. Intervention strategy: 1) Consult your healthcare provider for prediabetes management plan, 2) Achieve 5-7% body weight reduction through calorie-controlled diet, 3) Engage in 150 minutes weekly moderate-intensity physical activity, 4) Follow Mediterranean or DASH eating pattern, 5) Limit refined carbohydrates and added sugars, 6) Repeat A1C testing every 3-6 months to monitor progression, 7) Consider metformin therapy if BMI >25 with additional risk factors."
            else:
                return f"Your blood glucose is {glucose_value} mg/dL, which is within the normal range. This indicates healthy glucose metabolism and low diabetes risk. Maintenance recommendations: 1) Continue balanced diet with controlled portion sizes, 2) Maintain healthy body weight (BMI 18.5-24.9), 3) Engage in regular physical activity (150 minutes/week), 4) Limit sugary beverages and processed foods, 5) Ensure adequate sleep (7-9 hours nightly), 6) Manage stress levels, 7) Schedule routine health screenings including annual fasting glucose and A1C tests."
        except:
            return "I'm unable to access your blood glucose data from the assessment. Please ensure you've entered accurate glucose measurements in the health form, and I'll provide you with comprehensive medical guidance based on your specific readings."
    
    # BMI/weight questions - Use actual height/weight data with professional recommendations
    if any(word in message_lower for word in ['bmi', 'weight', 'obese', 'overweight']):
        try:
            height = float(user_data.get('height', 0)) / 100  # Convert cm to m
            weight = float(user_data.get('weight', 0))
            if height > 0 and weight > 0:
                bmi = weight / (height ** 2)
                if bmi >= 30:
                    return f"Your BMI is {bmi:.1f}, classified as obesity. This significantly increases your risk for cardiovascular disease, type 2 diabetes, hypertension, dyslipidemia, and certain cancers. Medical intervention recommended: 1) Consult your healthcare provider for comprehensive obesity management, 2) Target 5-10% body weight reduction over 6 months through 500-750 calorie daily deficit, 3) Engage in 250-300 minutes/week moderate-intensity exercise, 4) Consider behavioral therapy and medical nutrition therapy, 5) Your physician may discuss pharmacotherapy or bariatric surgery options, 6) Monitor comorbidities including blood pressure, lipids, and glucose regularly."
                elif bmi >= 25:
                    return f"Your BMI is {bmi:.1f}, classified as overweight. This increases health risks but is highly modifiable with lifestyle intervention. Recommended approach: 1) Target 5-7% body weight reduction through sustainable lifestyle changes, 2) Create 300-500 calorie daily deficit through diet modification, 3) Increase physical activity to 150-200 minutes/week moderate intensity, 4) Focus on portion control and nutrient-dense foods, 5) Address emotional eating and stress management, 6) Schedule quarterly health monitoring with your healthcare provider."
                elif bmi < 18.5:
                    return f"Your BMI is {bmi:.1f}, classified as underweight. This may indicate nutritional deficiencies or underlying health conditions. Medical evaluation recommended: 1) Consult your healthcare provider to rule out underlying medical conditions, 2) Work with registered dietitian for healthy weight gain strategy, 3) Target gradual weight gain of 0.5-1 pound weekly through calorie surplus, 4) Focus on nutrient-dense, high-protein foods, 5) Include strength training to build lean muscle mass, 6) Monitor for eating disorders or malabsorption issues."
                else:
                    return f"Your BMI is {bmi:.1f}, which is within the healthy range. This indicates optimal weight for your height and lower health risks. Maintenance strategy: 1) Continue current balanced eating patterns, 2) Maintain 150 minutes weekly moderate physical activity, 3) Monitor weight weekly and adjust intake if trending >5% from current, 4) Focus on whole foods, adequate protein, and portion awareness, 5) Prioritize sleep hygiene and stress management, 6) Schedule annual preventive health examinations."
            else:
                return "I cannot calculate your BMI due to missing height or weight data. Please complete the health assessment form with accurate measurements, and I'll provide you with comprehensive body composition analysis and recommendations."
        except:
            return "I'm unable to access your height and weight data from the assessment. Please ensure you've entered accurate measurements in the health form, and I'll provide you with detailed body composition guidance."
    
    # Cholesterol questions - Use actual cholesterol data
    if 'cholesterol' in message_lower:
        try:
            cholesterol_value = float(user_data.get('cholesterol', 0))
            if cholesterol_value >= 240:
                return f"Your cholesterol is {cholesterol_value} mg/dL, which is high. High cholesterol (≥240) significantly increases heart disease risk and requires medical intervention."
            elif cholesterol_value >= 200:
                return f"Your cholesterol is {cholesterol_value} mg/dL, which is elevated. Elevated cholesterol (200-239) increases heart disease risk and should be monitored."
            else:
                return f"Your cholesterol is {cholesterol_value} mg/dL, which is normal. Normal cholesterol (<200) indicates good cardiovascular health. Maintain your healthy lifestyle."
        except:
            return "I cannot access your cholesterol value. Please ensure you've completed the health assessment with accurate cholesterol data."
    
    # Age-related questions
    if 'age' in message_lower:
        try:
            age_value = int(user_data.get('age', 0))
            if age_value >= 65:
                return f"Your age is {age_value}. Age ≥65 is a natural risk factor for many health conditions. Regular medical check-ups and preventive care are especially important."
            elif age_value >= 45:
                return f"Your age is {age_value}. Age 45-64 is when many health risks begin to increase. This is a good time to focus on preventive health measures."
            else:
                return f"Your age is {age_value}. Younger age generally indicates lower baseline risk, but lifestyle factors are still important for long-term health."
        except:
            return "I cannot access your age data. Please ensure you've completed the health assessment."
    
    # Family history questions
    if 'family' in message_lower or 'history' in message_lower:
        family_history = user_data.get('familyHistory', '').lower()
        if 'diabetes' in family_history:
            return "Your family history includes diabetes, which increases your genetic predisposition for metabolic conditions. Regular monitoring and preventive measures are important."
        elif 'cardiovascular' in family_history or 'heart' in family_history:
            return "Your family history includes cardiovascular disease, which increases your genetic heart disease risk. Regular cardiac screening and heart-healthy lifestyle are important."
        elif 'multiple' in family_history:
            return "Your family history includes multiple health conditions, which indicates higher genetic risk factors. Comprehensive medical monitoring and preventive care are essential."
        else:
            return "Your family history appears clear of major health conditions, which is favorable for your long-term health risk profile."
    
    # Lifestyle advice
    if any(word in message_lower for word in ['improve', 'reduce', 'lower', 'advice']):
        risk_level = prediction_result.get('risk_level', 'Medium')
        if risk_level in ['Medium', 'High']:
            return "To improve your health risk: 1) Exercise regularly (30 minutes daily), 2) Eat a balanced diet rich in fruits and vegetables, 3) Maintain a healthy weight, 4) Monitor blood pressure and blood sugar, 5) Get regular health check-ups, 6) Avoid smoking and limit alcohol."
        else:
            return "To maintain your good health: Continue your current healthy habits, eat a balanced diet, exercise regularly, get adequate sleep, and schedule regular preventive health check-ups."
    
    # Default response
    return "I can help explain your health assessment results. You can ask me about your risk level, blood pressure, blood sugar, BMI, or general health advice. For specific medical concerns, please consult your healthcare provider."

def generate_30_day_plan(risk_level, user_data):
    """
    Generate personalized 30-day plan in 3 phases (1-10, 11-20, 21-30)
    """
    try:
        age = int(user_data.get('age', 40))
        bp = float(user_data.get('bloodPressure', 120))
        glucose = float(user_data.get('bloodSugar', 100))
        height = float(user_data.get('height', 170)) / 100
        weight = float(user_data.get('weight', 70))
        bmi = weight / (height ** 2) if height > 0 else 0
    except Exception:
        age, bp, glucose, bmi = 40, 120, 100, 25

    common_actions = [
        "Sleep 7-8 hours, same bedtime each day.",
        "Drink water instead of sugary drinks.",
        "Track blood pressure/glucose weekly.",
    ]

    if risk_level == 'Low':
        focus = [
            {
                "title": "Day 1-10: Focus",
                "description": "Build routines and keep metrics steady.",
                "actions": [
                    "10-15 minute walks after meals.",
                    "Add 2 extra servings of vegetables daily.",
                    f"Log weight and BMI (current BMI ~{bmi:.1f}).",
                ] + common_actions,
            },
            {
                "title": "Day 11-20: Improvement",
                "description": "Increase activity and refine meals.",
                "actions": [
                    "Aim for 7,500-10,000 steps per day.",
                    "Swap refined carbs for whole grains.",
                    "Add 2 strength sessions (bodyweight).",
                ],
            },
            {
                "title": "Day 21-30: Stabilization",
                "description": "Lock in habits and plan forward.",
                "actions": [
                    "Meal prep twice per week.",
                    "Schedule preventive check-up.",
                    "Set 3-month goals and monitor weekly.",
                ],
            },
        ]
    elif risk_level == 'Medium':
        focus = [
            {
                "title": "Day 1-10: Focus",
                "description": "Measure baselines and remove obvious risks.",
                "actions": [
                    f"Buy home BP monitor; log daily (current ~{bp} mmHg).",
                    f"Reduce added sugar to lower glucose (~{glucose} mg/dL).",
                    "Replace salty snacks; target <1500mg sodium/day.",
                ] + common_actions,
            },
            {
                "title": "Day 11-20: Improvement",
                "description": "Nutrition + movement upgrades.",
                "actions": [
                    f"Follow DASH/Mediterranean plate; support BMI {bmi:.1f}.",
                    "30 minutes brisk walking 5x/week.",
                    "Add 20 minutes light strength 2-3x/week.",
                ],
            },
            {
                "title": "Day 21-30: Stabilization",
                "description": "Maintain momentum and checkpoints.",
                "actions": [
                    "Meal prep with lean protein + veggies.",
                    "Weekly weigh-in and BP/glucose log review.",
                    f"Book clinician visit to review progress (age {age}).",
                ],
            },
        ]
    else:  # High risk
        focus = [
            {
                "title": "Day 1-10: Focus",
                "description": "Safety first and medical oversight.",
                "actions": [
                    f"Schedule doctor visit within 7 days (BP ~{bp} mmHg, glucose ~{glucose} mg/dL).",
                    "Start daily BP/glucose logs (AM/PM).",
                    "Remove sugary drinks and high-salt foods immediately.",
                ] + common_actions,
            },
            {
                "title": "Day 11-20: Improvement",
                "description": "Guided nutrition + gentle activity.",
                "actions": [
                    f"Dietitian-style plate: half vegetables, lean protein, whole grains; support BMI {bmi:.1f}.",
                    "10-20 minute slow walks after meals (as cleared).",
                    "Limit sodium <1000mg/day and avoid fried foods.",
                ],
            },
            {
                "title": "Day 21-30: Stabilization",
                "description": "Sustain under supervision.",
                "actions": [
                    "Review logs with clinician; adjust plan.",
                    "Set reminders for meds/monitoring if prescribed.",
                    "Plan follow-up labs (A1C, lipids, kidney function).",
                ],
            },
        ]

    return {
        "day_1_10": focus[0],
        "day_11_20": focus[1],
        "day_21_30": focus[2],
    }

def generate_risk_explanation(user_data, prediction_result):
    """
    Explain why the risk level was predicted with specific user values
    """
    analysis = analyze_health_values(user_data)
    risk_level = prediction_result.get('risk_level', 'Medium')
    risk_percentage = prediction_result.get('risk_percentage', 50)
    
    explanations = []
    
    # Blood Pressure Contribution with specific values
    try:
        bp_value = float(user_data.get('bloodPressure', 0))
        if bp_value >= 140:
            explanations.append(f"🚨 PROBLEM: High Blood Pressure ({bp_value} mmHg) - RISK: Your heart is working too hard to pump blood, which can damage arteries and lead to heart attack or stroke")
        elif bp_value >= 130:
            explanations.append(f"⚠️ PROBLEM: Elevated Blood Pressure ({bp_value} mmHg) - RISK: Your heart is under increased stress, raising your chances of heart disease and kidney problems")
        elif bp_value >= 120:
            explanations.append(f"📊 PROBLEM: Borderline High Blood Pressure ({bp_value} mmHg) - RISK: Your blood pressure is approaching dangerous levels that could harm your cardiovascular system")
    except:
        pass
    
    # Blood Sugar Contribution with specific values
    try:
        glucose_value = float(user_data.get('bloodSugar', 0))
        if glucose_value >= 126:
            explanations.append(f"🚨 PROBLEM: High Blood Sugar ({glucose_value} mg/dL) - RISK: Your body cannot process sugar properly, leading to diabetes that can damage nerves, kidneys, and cause blindness")
        elif glucose_value >= 100:
            explanations.append(f"⚠️ PROBLEM: Prediabetes Blood Sugar ({glucose_value} mg/dL) - RISK: Your blood sugar is too high, increasing your risk of developing full diabetes and heart disease")
    except:
        pass
    
    # BMI Contribution with specific values
    try:
        height = float(user_data.get('height', 0)) / 100  # Convert cm to m
        weight = float(user_data.get('weight', 0))
        if height > 0 and weight > 0:
            bmi = weight / (height ** 2)
            if bmi >= 30:
                explanations.append(f"🚨 PROBLEM: Obesity (BMI {bmi:.1f}) - RISK: Excess weight puts severe strain on your heart, joints, and organs, dramatically increasing diabetes and heart disease risk")
            elif bmi >= 25:
                explanations.append(f"⚠️ PROBLEM: Overweight (BMI {bmi:.1f}) - RISK: Extra weight burdens your heart and metabolism, raising your blood pressure and diabetes risk")
            elif bmi < 18.5:
                explanations.append(f"📊 PROBLEM: Underweight (BMI {bmi:.1f}) - RISK: Being too thin can weaken your immune system and indicate poor nutrition affecting overall health")
    except:
        pass
    
    # Cholesterol Contribution with specific values
    try:
        cholesterol_value = float(user_data.get('cholesterol', 0))
        if cholesterol_value >= 240:
            explanations.append(f"🚨 PROBLEM: High Cholesterol ({cholesterol_value} mg/dL) - RISK: Too much cholesterol clogs your arteries like plaque, blocking blood flow and causing heart attacks or strokes")
        elif cholesterol_value >= 200:
            explanations.append(f"⚠️ PROBLEM: Borderline High Cholesterol ({cholesterol_value} mg/dL) - RISK: Your cholesterol is starting to build up in arteries, slowly narrowing them and restricting blood flow to your heart")
    except:
        pass
    
    # Age Contribution with specific values
    try:
        age = int(user_data.get('age', 40))
        if age > 65:
            explanations.append(f"📊 FACTOR: Advanced Age ({age}) - RISK: Your heart and blood vessels naturally weaken with age, making heart disease more likely and recovery harder")
        elif age > 45:
            explanations.append(f"📊 FACTOR: Middle Age ({age}) - RISK: Your risk starts increasing as your body's natural protection against heart disease begins to decline")
    except:
        pass
    
    # Heart Rate Contribution with specific values
    try:
        heart_rate = int(user_data.get('heartRate', 70))
        if heart_rate > 100:
            explanations.append(f"⚠️ PROBLEM: High Resting Heart Rate ({heart_rate} bpm) - RISK: Your heart is working too hard even at rest, indicating poor fitness and potential heart strain")
        elif heart_rate < 60:
            explanations.append(f"📊 NOTE: Low Resting Heart Rate ({heart_rate} bpm) - RISK: Could be excellent fitness OR a heart rhythm problem needing medical check")
    except:
        pass
    
    # Family History Contribution with specific details
    family_history = user_data.get('familyHistory', '').lower()
    if 'diabetes' in family_history:
        explanations.append(f"🧬 PROBLEM: Family Diabetes History - RISK: You inherited genes that make diabetes more likely, requiring closer monitoring of blood sugar")
    if 'cardiovascular' in family_history or 'heart' in family_history:
        explanations.append(f"🧬 PROBLEM: Family Heart Disease History - RISK: Your genes make heart problems more likely, so you must be extra careful with diet and exercise")
    if 'multiple' in family_history:
        explanations.append(f"🧬 PROBLEM: Multiple Family Health Issues - RISK: You inherited several genetic risk factors, making comprehensive health monitoring essential")
    
    # Lifestyle Factors with specific details
    smoking = user_data.get('smoking', '').lower()
    if smoking == 'current':
        explanations.append(f"🚨 PROBLEM: Current Smoking - RISK: Smoking damages your blood vessels, reduces oxygen to your heart, and dramatically increases heart attack and stroke risk")
    elif smoking == 'former':
        explanations.append(f"📊 NOTE: Previous Smoking - RISK: Past smoking still caused some damage, but quitting has already started healing your body")
    
    exercise = user_data.get('exercise', '').lower()
    if exercise == 'none':
        explanations.append(f"🚨 PROBLEM: No Exercise - RISK: Your heart and muscles are weakening from inactivity, making heart disease and diabetes much more likely")
    elif exercise == 'light':
        explanations.append(f"⚠️ PROBLEM: Light Exercise Only - RISK: You're not getting enough activity to protect your heart and prevent metabolic problems")
    
    alcohol = user_data.get('alcohol', '').lower()
    if alcohol == 'heavy':
        explanations.append(f"🚨 PROBLEM: Heavy Alcohol Use - RISK: Alcohol is raising your blood pressure, damaging your liver, and increasing heart disease risk")
    elif alcohol == 'moderate':
        explanations.append(f"📊 NOTE: Moderate Alcohol - RISK: Some alcohol might be okay, but excess could still harm your heart and liver")
    
    # Temperature and Oxygen Saturation if concerning
    try:
        temperature = float(user_data.get('temperature', 98.6))
        if temperature > 100.4:
            explanations.append(f"🚨 PROBLEM: Fever ({temperature}°F) - RISK: Your body is fighting infection, which puts extra stress on your heart and cardiovascular system")
        elif temperature < 97.0:
            explanations.append(f"📊 NOTE: Low Temperature ({temperature}°F) - RISK: Could indicate thyroid or metabolic problems affecting your overall health")
    except:
        pass
    
    try:
        oxygen = float(user_data.get('oxygenSaturation', 98))
        if oxygen < 95:
            explanations.append(f"🚨 PROBLEM: Low Oxygen ({oxygen}%) - RISK: Your body isn't getting enough oxygen, indicating lung or heart problems that need immediate attention")
    except:
        pass
    
    # If no specific factors found, provide general explanation with risk percentage
    if not explanations:
        if risk_level == 'Low':
            explanations.append(f"✅ GOOD: Normal Health Metrics - RISK: Your values are healthy, maintaining low risk at {risk_percentage:.1f}% - keep up your healthy habits!")
        elif risk_level == 'Medium':
            explanations.append(f"⚠️ MODERATE: Mixed Health Factors - RISK: Some values need attention, creating medium risk at {risk_percentage:.1f}% - focus on improvement areas")
        else:
            explanations.append(f"🚨 HIGH: Multiple Health Problems - RISK: Several concerning values create high risk at {risk_percentage:.1f}% - seek medical attention soon")
    
    return explanations

# ========================================
# API ENDPOINTS
# ========================================

@app.route('/')
def home():
    """
    Home endpoint - API information
    """
    return jsonify({
        'message': 'Disease Risk Prediction API',
        'version': '2.0.0',
        'status': 'running',
        'features': [
            'Disease Risk Prediction',
            'Health Chatbot',
            '30-Day Health Plan',
            'Risk Explanation'
        ],
        'endpoints': {
            '/predict': 'POST - Predict disease risk',
            '/chat': 'POST - Health chatbot (rule-based)',
            '/health-plan': 'POST - Generate 30-day health plan',
            '/risk-explanation': 'POST - Explain risk factors',
            '/health': 'GET - Health check'
        }
    })

@app.route('/health')
def health_check():
    """
    Health check endpoint
    """
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'scaler_loaded': scaler is not None
    })

@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict disease risk based on input data
    """
    try:
        # Get input data
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        # Validate input
        errors = validate_input_data(data)
        if errors:
            return jsonify({'error': 'Validation failed', 'details': errors}), 400
        
        # Preprocess input
        features = preprocess_input_data(data)
        if features is None:
            return jsonify({'error': 'Failed to preprocess input data'}), 400
        
        # Scale features
        features_scaled = scaler.transform(features)
        
        # Make prediction
        prediction = model.predict(features_scaled)[0]
        probability = model.predict_proba(features_scaled)[0][1]  # Probability of positive class
        
        # Calculate risk level
        risk_level = calculate_risk_level(probability)
        risk_percentage = probability * 100

        # Smart contributing factors and summary
        contributing_factors = build_contributing_factors(data)
        risk_summary = generate_risk_summary(risk_percentage, contributing_factors)

        # Health score
        score = calculate_health_score(data)
        score_info = health_score_meaning(score)

        # Recommendations (simple, based on level)
        recommendations = []
        if risk_level == "High":
            recommendations = [
                "Consult a healthcare provider within 1-2 weeks.",
                "Begin daily monitoring of blood pressure and glucose.",
                "Adopt a low-sugar, low-salt meal plan immediately.",
                "Add 20-30 minutes of light walking most days."
            ]
        elif risk_level == "Medium":
            recommendations = [
                "Increase weekly activity to at least 150 minutes.",
                "Reduce added sugar and processed foods.",
                "Check blood pressure at least once per week.",
                "Prioritize 7-8 hours of sleep."
            ]
        else:
            recommendations = [
                "Maintain your current healthy habits.",
                "Stay active with regular walks and stretching.",
                "Keep annual health check-ups.",
                "Limit sugary drinks and high-salt snacks."
            ]

        # Store latest prediction data for chatbot context
        global latest_prediction_data
        latest_prediction_data = {
            'user_data': data,
            'prediction_result': {
                'prediction': int(prediction),
                'risk_percentage': round(risk_percentage, 2),
                'risk_level': risk_level,
                'risk_summary': risk_summary,
                'contributing_factors': contributing_factors,
                'health_score': score,
                'health_score_info': score_info,
                'recommendations': recommendations
            }
        }

        result = {
            "risk_percentage": round(risk_percentage, 2),
            "risk_level": risk_level,
            "risk_summary": risk_summary,
            "contributing_factors": contributing_factors,
            "health_score": score,
            "health_score_info": score_info,
            "recommendations": recommendations,
            "model_info": {
                "model_type": model_metadata.get('model_type', 'Unknown') if model_metadata else 'Unknown',
                "accuracy": model_metadata.get('accuracy', '0.75') if model_metadata else '0.75',
                "input_features": feature_columns
            },
            "input_values": data
        }

        return jsonify(result)
        
    except Exception as e:
        print(f"Prediction error: {e}")
        return jsonify({'error': 'Prediction failed', 'details': str(e)}), 500

# ========================================
# NEW FEATURE ENDPOINTS
# ========================================

@app.route('/chat', methods=['POST'])
def health_chatbot():
    """
    Health chatbot endpoint - rule-based responses
    EXACT INPUT FORMAT: {"user_question": string, "latest_prediction": {...}}
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Message is required'}), 400
        
        user_question = data.get('user_question') or data.get('message')
        if not user_question:
            return jsonify({'error': 'Message is required'}), 400

        latest_prediction = data.get('latest_prediction', {})
        
        # Extract prediction data
        if latest_prediction:
            risk_percentage = latest_prediction.get('risk_percentage', 50)
            risk_level = latest_prediction.get('risk_level', 'Medium')
            input_values = latest_prediction.get('input_values', {})
            contrib = latest_prediction.get('contributing_factors', [])
            summary = latest_prediction.get('risk_summary')
        else:
            # Use global latest prediction data if available
            if latest_prediction_data:
                user_data = latest_prediction_data['user_data']
                prediction_result = latest_prediction_data['prediction_result']
                risk_percentage = prediction_result.get('risk_percentage', 50)
                risk_level = prediction_result.get('risk_level', 'Medium')
                input_values = user_data
                contrib = prediction_result.get('contributing_factors', [])
                summary = prediction_result.get('risk_summary')
            else:
                risk_percentage = 50
                risk_level = 'Medium'
                input_values = {}
                contrib = []
                summary = None
        
        # Generate response using latest context
        response = generate_chatbot_response(user_question, input_values, {
            'risk_percentage': risk_percentage,
            'risk_level': risk_level,
            'contributing_factors': contrib,
            'risk_summary': summary
        })
        
        return jsonify({'reply': response})
        
    except Exception as e:
        print(f"Chatbot error: {e}")
        return jsonify({'error': 'Chatbot response failed', 'details': str(e)}), 500

@app.route('/health-plan', methods=['POST'])
def generate_health_plan():
    """
    Generate 30-day health improvement plan
    """
    try:
        data = request.get_json()
        
        if not data or 'risk_level' not in data:
            return jsonify({'error': 'Risk level is required'}), 400
        
        risk_level = data['risk_level']
        
        # Use latest user data if available
        if latest_prediction_data:
            user_data = latest_prediction_data['user_data']
        else:
            user_data = {}
        
        # Generate plan
        plan = generate_30_day_plan(risk_level, user_data)
        
        return jsonify({"plan": plan, "risk_level": risk_level})
        
    except Exception as e:
        print(f"Health plan error: {e}")
        return jsonify({'error': 'Health plan generation failed', 'details': str(e)}), 500

@app.route('/risk-explanation', methods=['POST'])
def explain_risk():
    """
    Explain why the risk was predicted
    """
    try:
        data = request.get_json()
        
        # Use latest prediction data if available, otherwise provide general explanations
        if latest_prediction_data:
            user_data = latest_prediction_data['user_data']
            prediction_result = latest_prediction_data['prediction_result']
        else:
            # Provide general health risk explanations when no prediction data is available
            general_explanations = [
                "📊 GENERAL: Health Risk Factors - RISK: Multiple factors contribute to disease risk including blood pressure, blood sugar, BMI, age, family history, and lifestyle choices",
                "🩺 BLOOD PRESSURE: Normal <120/80 mmHg - RISK: Higher values increase heart disease and stroke risk",
                "🍯 BLOOD SUGAR: Normal <100 mg/dL fasting - RISK: Higher values indicate diabetes risk",
                "⚖️ BMI: Normal 18.5-24.9 - RISK: Higher values increase multiple health risks",
                "🧬 FAMILY HISTORY: Genetic factors - RISK: Family history of diabetes or heart disease increases your risk",
                "🚭 LIFESTYLE: Smoking, alcohol, exercise - RISK: Poor lifestyle choices significantly increase health risks",
                "📈 AGE: Natural risk factor - RISK: Risk increases with age, especially after 45",
                "💡 PREVENTION: Regular check-ups, healthy diet, exercise, and monitoring can reduce most health risks"
            ]
            return jsonify({'explanations': general_explanations})
        
        # Generate explanations based on actual user data
        explanations = generate_risk_explanation(user_data, prediction_result)
        
        return jsonify({'explanations': explanations})
        
    except Exception as e:
        print(f"Risk explanation error: {e}")
        return jsonify({'error': 'Risk explanation failed', 'details': str(e)}), 500


@app.route('/data-info', methods=['GET'])
def data_info():
    """
    Data transparency for viva/placement discussions
    """
    return jsonify({
        "dataset": "Pima Indians Diabetes Dataset (UCI)",
        "model": model_metadata.get('model_type', 'RandomForest') if model_metadata else "RandomForest",
        "input_features": feature_columns,
        "approx_accuracy": model_metadata.get('accuracy', '0.75') if model_metadata else "0.75",
        "disclaimer": "Educational tool; not a clinical diagnostic. Always consult healthcare professionals."
    })

# ========================================
# ERROR HANDLING
# ========================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

# ========================================
# APPLICATION INITIALIZATION
# ========================================

if __name__ == '__main__':
    # Load model and scaler before starting the server
    if load_model_and_scaler():
        print("Starting Flask server...")
        print("Server will be available at: http://localhost:5000")
        print("API Endpoint: http://localhost:5000/predict")
        print("Health Check: http://localhost:5000/health")
        
        # Run the Flask app
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=True
        )
    else:
        print("Failed to load model and scaler. Please run model_training.py first.")
        exit(1)
