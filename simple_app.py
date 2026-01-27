"""
Disease Risk Prediction - Simple Flask Backend
==============================================
College placement-ready ML project
Author: Senior ML Engineer & Mentor

REQUIREMENTS FULFILLED:
✅ STEP 1: Data handling with diabetes.csv
✅ STEP 2: ML Model (Random Forest)
✅ STEP 3: Flask Backend with exact endpoints
✅ STEP 4: Rule-based chatbot (NO OpenAI)
✅ STEP 5: 30-day health plan
✅ STEP 6: Simple frontend
✅ STEP 7: Error handling & stability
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

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Global variables
model = None
scaler = None
model_accuracy = 0

# ========================================
# STEP 1: DATA HANDLING
# ========================================

def load_and_prepare_data():
    """
    Load diabetes.csv and prepare data
    TARGET COLUMN: 'Outcome' (0 = No Diabetes, 1 = Diabetes)
    FEATURES: 8 columns (Pregnancies, Glucose, BloodPressure, etc.)
    """
    print("📊 STEP 1: DATA HANDLING")
    print("=" * 40)
    
    # Load the CSV file
    df = pd.read_csv('data/diabetes.csv')
    print(f"✅ Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    
    # TARGET COLUMN: 'Outcome' (clearly documented)
    print(f"🎯 TARGET COLUMN: 'Outcome' (0=No Diabetes, 1=Diabetes)")
    print(f"📈 Target distribution: {df['Outcome'].value_counts().to_dict()}")
    
    # FEATURES: All columns except 'Outcome'
    feature_columns = [col for col in df.columns if col != 'Outcome']
    print(f"📋 FEATURES ({len(feature_columns)}): {feature_columns}")
    
    # Split into X (features) and y (target)
    X = df[feature_columns]
    y = df['Outcome']
    
    # Handle missing values safely (replace 0s with median for certain columns)
    columns_to_fix = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
    for col in columns_to_fix:
        if col in X.columns:
            X[col] = X[col].replace(0, X[col].median())
    
    print("✅ Missing values handled safely")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print(f"✅ Data split: {X_train.shape[0]} train, {X_test.shape[0]} test")
    
    return X_train, X_test, y_train, y_test, feature_columns

# ========================================
# STEP 2: ML MODEL
# ========================================

def train_model():
    """
    Train Random Forest model using Scikit-learn
    Save model and scaler using joblib
    """
    global model, scaler, model_accuracy
    
    print("\n🤖 STEP 2: ML MODEL")
    print("=" * 40)
    
    # Load and prepare data
    X_train, X_test, y_train, y_test, feature_columns = load_and_prepare_data()
    
    # Scale numeric features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    print("✅ Features scaled using StandardScaler")
    
    # Train Random Forest model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    print("✅ Random Forest model trained")
    
    # Evaluate model
    y_pred = model.predict(X_test_scaled)
    model_accuracy = accuracy_score(y_test, y_pred)
    print(f"✅ Model accuracy: {model_accuracy:.2%}")
    
    # Save model and scaler
    joblib.dump(model, 'model.pkl')
    joblib.dump(scaler, 'scaler.pkl')
    print("✅ Model and scaler saved using joblib")
    
    return feature_columns

def load_model():
    """Load saved model and scaler"""
    global model, scaler
    
    if os.path.exists('model.pkl') and os.path.exists('scaler.pkl'):
        model = joblib.load('model.pkl')
        scaler = joblib.load('scaler.pkl')
        print("✅ Model and scaler loaded")
        return True
    else:
        print("❌ Model files not found. Training new model...")
        train_model()
        return True

# ========================================
# STEP 3: FLASK BACKEND - EXACT ENDPOINTS
# ========================================

@app.route('/predict', methods=['POST'])
def predict():
    """
    FIXED ML PREDICTION ENDPOINT:
    Input: User health values (JSON) - Diabetes dataset features only
    Output: {"risk_percentage": number, "risk_level": "Low Risk|Medium Risk|High Risk", "main_reasons": []}
    """
    try:
        data = request.get_json()
        
        # Validate input
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        # TASK 2: EXACT FEATURE ORDER - Construct features in EXACT training order
        # [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]
        features = [
            float(data.get('pregnancies', 0)),                    # 0: Pregnancies
            float(data.get('glucose', 100)),                      # 1: Glucose
            float(data.get('bloodPressure', 80)),                 # 2: BloodPressure
            float(data.get('skinThickness', 20)),                 # 3: SkinThickness
            float(data.get('insulin', 80)),                       # 4: Insulin
            float(data.get('bmi', 25)),                           # 5: BMI
            float(data.get('diabetesPedigreeFunction', 0.5)),     # 6: DiabetesPedigreeFunction
            float(data.get('age', 30))                            # 7: Age
        ]
        
        # TASK 3: FIX SCALING - Use scaler.transform() only (NEVER fit or fit_transform)
        features_scaled = scaler.transform([features])
        
        # TASK 1: FIX ML PREDICTION LOGIC - Use predict_proba() with strict thresholds
        probability = model.predict_proba(features_scaled)[0][1]  # Probability of class = 1 (disease risk)
        risk_percentage = round(probability * 100, 2)
        
        # STRICT risk mapping based on probability thresholds
        # PRACTICAL: Adjusted thresholds based on model behavior
        if probability >= 0.50:  # Adjusted to 0.50 for High Risk
            risk_level = "High Risk"
        elif probability >= 0.30:  # Adjusted to 0.30 for Medium Risk
            risk_level = "Medium Risk"
        else:
            risk_level = "Low Risk"
        
        # TASK 5: FIX EXPLANATION LOGIC - Generate main reasons with FIXED thresholds
        main_reasons = []
        glucose = float(data.get('glucose', 100))
        bp = float(data.get('bloodPressure', 80))
        bmi = float(data.get('bmi', 25))
        age = float(data.get('age', 30))
        dpf = float(data.get('diabetesPedigreeFunction', 0.5))
        
        # Apply FIXED thresholds for risk factors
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
        
        # EXACT OUTPUT FORMAT AS REQUIRED
        result = {
            "risk_percentage": risk_percentage,
            "risk_level": risk_level,
            "main_reasons": main_reasons
        }
        
        # Store for chatbot and new features
        app.config['last_prediction'] = {
            'result': result,
            'input_values': data,
            'probability': probability
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

@app.route('/chat', methods=['POST'])
def chat():
    """
    FEATURE 1: HEALTH CHATBOT (NON-GENERATIVE, SAFE)
    EXACT ENDPOINT AS REQUIRED:
    Input: {"user_question": string, "latest_prediction": {...}}
    Output: Rule-based chatbot response
    """
    try:
        data = request.get_json()
        
        # Validate exact input format
        if not data or 'user_question' not in data:
            return jsonify({'error': 'user_question is required'}), 400
        
        user_question = data['user_question'].lower()
        latest_prediction = data.get('latest_prediction', {})
        
        # Extract prediction data
        risk_percentage = latest_prediction.get('risk_percentage', 50)
        risk_level = latest_prediction.get('risk_level', 'Medium Risk')
        risk_message = latest_prediction.get('risk_message', 'No assessment available')
        input_values = latest_prediction.get('input_values', {})
        probability = latest_prediction.get('probability', 0.5)
        
        # RULE-BASED CHATBOT LOGIC (NO OpenAI APIs)
        response = generate_chatbot_response(user_question, risk_percentage, risk_level, input_values)
        
        return jsonify({'reply': response})
        
    except Exception as e:
        return jsonify({'error': f'Chat failed: {str(e)}'}), 500

@app.route('/health-plan', methods=['POST'])
def health_plan():
    """
    FEATURE 2: 30-DAY HEALTH IMPROVEMENT PLAN
    Generate structured 30-day plan based on risk level
    """
    try:
        data = request.get_json()
        
        if not data or 'risk_level' not in data:
            return jsonify({'error': 'risk_level is required'}), 400
        
        risk_level = data['risk_level']
        input_values = data.get('input_values', {})
        
        # Generate structured plan
        plan = generate_30_day_plan_structured(risk_level, input_values)
        
        return jsonify(plan)
        
    except Exception as e:
        return jsonify({'error': f'Health plan generation failed: {str(e)}'}), 500

@app.route('/risk-explanation', methods=['POST'])
def risk_explanation():
    """
    FEATURE 3: RISK REASON EXPLANATION (WHY THIS RISK)
    Explain WHY the model predicted this risk in simple human language
    """
    try:
        data = request.get_json()
        
        if not data or 'input_values' not in data:
            return jsonify({'error': 'input_values is required'}), 400
        
        input_values = data['input_values']
        risk_level = data.get('risk_level', 'Medium Risk')
        
        # Generate explanations
        explanations = generate_risk_explanations(input_values, risk_level)
        
        return jsonify({'explanations': explanations})
        
    except Exception as e:
        return jsonify({'error': f'Risk explanation failed: {str(e)}'}), 500

# ========================================
# FEATURE 1: ENHANCED CHATBOT LOGIC
# ========================================

def generate_chatbot_response(question, risk_percentage, risk_level, input_values):
    """
    FRIENDLY, FLEXIBLE, CONTEXT-AWARE CHATBOT
    TASK 1-6: Intent detection with natural, friendly responses
    """
    
    # Extract user values for context awareness
    glucose = float(input_values.get('glucose', 100))
    bp = float(input_values.get('bloodPressure', 80))
    bmi = float(input_values.get('bmi', 25))
    age = float(input_values.get('age', 30))
    dpf = float(input_values.get('diabetesPedigreeFunction', 0.5))
    
    # Convert to lowercase for case-insensitive matching
    question_lower = question.lower()
    
    # TASK 1: INTENT DETECTION (Order matters - most specific first)
    
    # WHY_RISK INTENT (check before greeting to avoid conflicts)
    if any(phrase in question_lower for phrase in ['why is my risk', 'why do i have', 'what causes this', 'why is this']) or \
       (any(word in question_lower for word in ['why', 'reason', 'cause']) and any(word in question_lower for word in ['risk', 'high', 'medium', 'low'])):
        reasons = []
        
        # FIXED explanation thresholds with friendly tone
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
            return f"Good question! 🤔 Your {risk_level} ({risk_percentage}%) is mainly due to: {', '.join(reasons)}. The ML model analyzes how these factors combine to assess diabetes risk. Would you like specific advice for improving any of these areas?"
        else:
            return f"Your {risk_level} ({risk_percentage}%) comes from the ML model's analysis of all your health factors combined. While no single factor is extremely high, the overall pattern suggests this risk level. The good news is you can still work on prevention!"
    
    # GENERAL_HELP INTENT (specific phrases first)
    elif any(phrase in question_lower for phrase in ['what should i do', 'what should i', 'how to improve', 'how to avoid', 'help me', 'what can i do', 'how do i']):
        # Context-aware response based on risk level
        if risk_level == "High Risk":
            priority_factors = []
            if glucose > 140:
                priority_factors.append(f"glucose control (yours: {glucose} mg/dL)")
            if bp > 130:
                priority_factors.append(f"blood pressure management (yours: {bp} mmHg)")
            if bmi > 30 or bmi < 18.5:
                priority_factors.append(f"weight management (BMI: {bmi:.1f})")
            
            if priority_factors:
                return f"Great question! 😊 Since you have {risk_level}, I'd recommend focusing on: {', '.join(priority_factors)}. Start with small changes like reducing sugar, walking daily, and monitoring your health. Would you like specific tips for any of these areas?"
            else:
                return f"Good question! With {risk_level}, focus on overall lifestyle improvements: balanced diet, regular exercise, stress management, and regular health check-ups. Your risk comes from the combined effect of multiple factors."
        
        elif risk_level == "Medium Risk":
            return f"That's smart thinking! 👍 With {risk_level}, you're in a great position to prevent future problems. Focus on maintaining healthy habits: balanced nutrition, regular activity, and monitoring key values like glucose ({glucose}) and BP ({bp}). Small consistent changes make a big difference!"
        
        else:  # Low Risk
            return f"Excellent question! 🌟 You have {risk_level}, which is great! Keep up your healthy lifestyle. Continue with balanced eating, regular exercise, and routine health monitoring. Prevention is always better than treatment!"
    
    # FACTOR_SPECIFIC INTENT
    elif any(word in question_lower for word in ['bp', 'blood pressure', 'pressure']):
        if bp > 130:
            return f"Your blood pressure is {bp} mmHg, which is above the healthy threshold of 130. 🩺 This contributes to your {risk_level}. To improve: reduce salt intake, do cardio exercise, manage stress, and consider seeing a doctor for monitoring."
        else:
            return f"Good news! Your blood pressure ({bp} mmHg) is within the healthy range (<130). 👍 This factor isn't contributing to elevated risk. Keep up the good work with heart-healthy habits!"
    
    elif any(word in question_lower for word in ['glucose', 'sugar', 'blood sugar']):
        if glucose > 140:
            return f"Your glucose level is {glucose} mg/dL, which exceeds the healthy threshold of 140. 🍎 This is a significant factor in your {risk_level}. To improve: reduce sugary foods, increase fiber intake, walk after meals, and monitor regularly."
        else:
            return f"Great news! Your glucose ({glucose} mg/dL) is below the risk threshold of 140. ✅ This factor supports lower diabetes risk. Keep maintaining good blood sugar control!"
    
    elif any(word in question_lower for word in ['bmi', 'weight', 'obesity', 'overweight']):
        if bmi > 30:
            return f"Your BMI is {bmi:.1f}, which is in the obesity range (>30). ⚖️ This significantly impacts your {risk_level}. Focus on gradual weight loss through portion control, increased activity, and sustainable diet changes."
        elif bmi < 18.5:
            return f"Your BMI is {bmi:.1f}, which is below the healthy range (18.5-30). 📊 Being underweight can also pose health risks. Consider consulting a healthcare provider about healthy weight gain strategies."
        else:
            return f"Your BMI ({bmi:.1f}) is in the healthy range (18.5-30)! 🎉 This factor supports your overall health. Maintain your current weight through balanced nutrition and regular activity."
    
    elif any(word in question_lower for word in ['age', 'getting older', 'aging']):
        if age > 60:
            return f"At {age} years, age is a contributing factor to your {risk_level} since diabetes risk naturally increases after 60. 👴 Focus on age-appropriate exercise, regular health monitoring, and preventive care."
        else:
            return f"At {age} years, age isn't a major risk factor for you (risk increases significantly after 60). 🌟 You have time on your side for prevention and healthy lifestyle building!"
    
    # PLAN_INTENT
    elif any(word in question_lower for word in ['plan', '30 day', '30-day', 'routine', 'schedule', 'program']):
        return f"Absolutely! 📅 I can create a personalized 30-day improvement plan for your {risk_level}. It will focus on your specific factors like glucose ({glucose}), BP ({bp}), and BMI ({bmi:.1f}). The plan includes weekly goals for diet, exercise, and monitoring. Would you like me to generate it?"
    
    # Multiple factors mentioned
    elif len([word for word in ['glucose', 'bp', 'bmi', 'weight', 'pressure'] if word in question_lower]) > 1:
        factors_status = []
        if glucose > 140:
            factors_status.append(f"glucose needs attention ({glucose} mg/dL)")
        if bp > 130:
            factors_status.append(f"BP needs attention ({bp} mmHg)")
        if bmi > 30 or bmi < 18.5:
            factors_status.append(f"BMI needs attention ({bmi:.1f})")
        
        if factors_status:
            return f"Looking at your multiple factors: {', '.join(factors_status)}. These combine to create your {risk_level}. I'd suggest prioritizing the highest values first. Which factor would you like specific advice about?"
        else:
            return f"Your main factors look good: glucose {glucose}, BP {bp}, BMI {bmi:.1f}. Your {risk_level} comes from the overall pattern. Keep maintaining these healthy levels!"
    
    # Improvement/advice questions (enhanced)
    elif any(word in question_lower for word in ['improve', 'reduce', 'lower', 'better', 'fix', 'change']):
        suggestions = []
        
        if glucose > 140:
            suggestions.append("🍎 Glucose: Cut sugary drinks, eat more vegetables, walk after meals")
        if bp > 130:
            suggestions.append("🩺 Blood Pressure: Reduce salt, do cardio, manage stress")
        if bmi > 30:
            suggestions.append("⚖️ Weight: Create small calorie deficit, increase daily activity")
        elif bmi < 18.5:
            suggestions.append("⚖️ Weight: Add healthy calories, try strength training")
        if age > 60:
            suggestions.append("👴 Age: Stay active with age-appropriate exercise, regular check-ups")
        if dpf > 0.5:
            suggestions.append("🧬 Genetics: Extra vigilance with lifestyle, regular screening")
        
        if suggestions:
            return f"Here are personalized tips for your {risk_level}:\n\n" + "\n".join(suggestions) + f"\n\nStart with 1-2 changes and build gradually. Small consistent steps lead to big improvements! 💪"
        else:
            return f"You're doing well! For your {risk_level}, focus on maintaining: balanced diet, regular exercise, good sleep, stress management, and routine health monitoring. Consistency is key! 🌟"
    
    # GREETING INTENT (check after more specific intents)
    elif any(word in question_lower for word in ['hi', 'hello', 'hey', 'good morning', 'good afternoon']):
        return f"Hi there! 👋 I've reviewed your health assessment and you have {risk_level} ({risk_percentage}%). I'm here to help explain your results, suggest improvements, or answer any questions about your health factors. What would you like to know?"
    
    # Worry/concern expressions
    elif any(phrase in question_lower for phrase in ['worried', 'scary', 'scared', 'concerned', 'afraid']):
        if risk_level == "High Risk":
            return f"I understand your concern. 💙 Having {risk_level} can feel overwhelming, but remember - this is a prediction, not a diagnosis. Many factors can be improved with lifestyle changes. Focus on the controllable factors like glucose ({glucose}) and BP ({bp}). Small steps make a big difference!"
        else:
            return f"I understand you might feel concerned, but your {risk_level} is actually manageable! 😊 Focus on maintaining healthy habits and you're on the right track. Remember, this is just a risk assessment to help guide healthy choices."
    
    # Doctor/medical questions
    elif any(word in question_lower for word in ['doctor', 'physician', 'medical', 'hospital']):
        if risk_level == "High Risk":
            return f"With {risk_level}, it's wise to consult a healthcare professional for personalized medical advice. 🩺 They can provide proper diagnosis, monitoring, and treatment if needed. This tool is educational only - always prioritize professional medical guidance!"
        else:
            return f"Regular check-ups are always good! 👩‍⚕️ With your {risk_level}, routine monitoring is sufficient unless you have specific concerns. This assessment is educational - consult healthcare professionals for medical decisions."
    
    # TASK 4: FALLBACK RESPONSE
    else:
        return f"I want to help you with your {risk_level}! 😊 I can explain:\n• Why you have this risk level\n• Specific factors (glucose, BP, BMI, age)\n• Improvement strategies\n• 30-day health plans\n\nWhat would you like to know more about?"

# ========================================
# FEATURE 2: 30-DAY STRUCTURED PLAN
# ========================================

def generate_30_day_plan_structured(risk_level, input_values):
    """
    TASK 6: FIXED 30-DAY PLAN MAPPING - Map plans ONLY by ML risk_level
    """
    
    # Extract user values for personalization
    glucose = float(input_values.get('glucose', 100))
    bp = float(input_values.get('bloodPressure', 80))
    bmi = float(input_values.get('bmi', 25))
    age = float(input_values.get('age', 30))
    
    if risk_level == 'Low Risk':
        # Maintenance plan for low risk
        plan = {
            "week1": "🎯 MAINTENANCE PHASE\n• Continue current healthy lifestyle\n• Track daily: weight, BP, meals\n• Add 10-minute walks after meals\n• Sleep 7-8 hours consistently",
            
            "week2": "🥗 OPTIMIZE NUTRITION\n• Increase vegetables to 5 servings daily\n• Choose whole grains over refined carbs\n• Maintain balanced portions\n• Stay hydrated with 8 glasses water daily",
            
            "week3": "💪 ENHANCE FITNESS\n• Continue regular physical activity\n• Add variety: swimming, cycling, dancing\n• Include 2 strength training sessions weekly\n• Take active breaks during work",
            
            "week4": "📊 PREVENTIVE MONITORING\n• Schedule annual health check-up\n• Continue healthy eating patterns\n• Set long-term wellness goals\n• Maintain all established healthy habits"
        }
    
    elif risk_level == 'Medium Risk':
        # Improvement plan for medium risk
        plan = {
            "week1": f"🚨 IMPROVEMENT PHASE\n• Monitor BP daily (current: {bp} mmHg, target: <130)\n• Check blood sugar weekly (current: {glucose} mg/dL, target: <140)\n• Reduce sodium to <2000mg/day\n• Start food diary to track eating patterns",
            
            "week2": f"🥗 DIETARY IMPROVEMENTS\n• Follow DASH diet: fruits, vegetables, lean proteins\n• Cut added sugars by 50% to help glucose levels\n• Increase fiber to 25-30g daily\n• Control portions to support BMI {bmi:.1f} (target: 18.5-30)",
            
            "week3": f"💪 INCREASE ACTIVITY\n• Walk briskly 30 minutes, 5 days/week\n• Add resistance training 2x/week\n• Take movement breaks every hour\n• Consider age-appropriate activities (age {age})",
            
            "week4": "📊 PROGRESS REVIEW\n• Schedule doctor visit to review progress\n• Plan sustainable long-term habits\n• Set up monthly health metric tracking\n• Adjust plan based on improvements"
        }
    
    else:  # High Risk
        # Risk reduction + strong doctor consultation advice
        plan = {
            "week1": f"🚨 IMMEDIATE RISK REDUCTION\n• URGENT: Schedule doctor appointment within 1 week\n• Monitor BP twice daily (current: {bp} mmHg, critical >130)\n• Check blood sugar daily (current: {glucose} mg/dL, critical >140)\n• Eliminate all high-risk foods immediately",
            
            "week2": f"🥗 STRICT DIETARY INTERVENTION\n• Follow medical nutrition therapy plan\n• Reduce sodium to <1500mg/day\n• Cut added sugars by 75%\n• Focus on weight management (current BMI: {bmi:.1f}, critical >30 or <18.5)",
            
            "week3": f"💪 SUPERVISED ACTIVITY\n• Start with gentle activity (get doctor clearance first)\n• Gradually increase as medically approved\n• Add resistance training if cleared by doctor\n• Consider age {age} and current health status",
            
            "week4": "📊 MEDICAL FOLLOW-UP\n• Follow up with doctor for medication review\n• Continue strict monitoring of all vital signs\n• Adjust treatment plan as prescribed\n• Plan long-term medical management strategy"
        }
    
    return plan

# ========================================
# FEATURE 3: RISK EXPLANATION LOGIC
# ========================================

def generate_risk_explanations(input_values, risk_level):
    """
    FIXED RISK EXPLANATION LOGIC - Uses FIXED thresholds and ML risk levels
    TASK 4: Remove hardcoded text - explanations based on ML probability logic
    """
    
    explanations = []
    
    # Extract values
    glucose = float(input_values.get('glucose', 100))
    bp = float(input_values.get('bloodPressure', 80))
    bmi = float(input_values.get('bmi', 25))
    age = float(input_values.get('age', 30))
    pregnancies = int(input_values.get('pregnancies', 0))
    insulin = float(input_values.get('insulin', 80))
    dpf = float(input_values.get('diabetesPedigreeFunction', 0.5))
    
    # Main assessment based on ML risk level
    if risk_level == 'High Risk':
        explanations.append("🚨 ASSESSMENT: According to the ML model probability calculation, you have HIGH RISK for diabetes based on these factors:")
        
        # TASK 5: FIXED explanation thresholds
        if glucose > 140:
            explanations.append(f"🚨 HIGH BLOOD GLUCOSE ({glucose} mg/dL) - Exceeds risk threshold of 140 mg/dL. This is a major diabetes risk factor.")
        if bp > 130:
            explanations.append(f"🚨 HIGH BLOOD PRESSURE ({bp} mmHg) - Exceeds risk threshold of 130 mmHg. This contributes to diabetes risk.")
        if bmi > 30:
            explanations.append(f"🚨 OBESITY (BMI {bmi:.1f}) - Exceeds risk threshold of 30. This significantly increases diabetes risk.")
        elif bmi < 18.5:
            explanations.append(f"🚨 UNDERWEIGHT (BMI {bmi:.1f}) - Below healthy threshold of 18.5. This can also pose health risks.")
        if age > 60:
            explanations.append(f"📊 AGE-RELATED RISK ({age} years) - Exceeds risk threshold of 60. Diabetes risk increases with age.")
        if dpf > 0.5:
            explanations.append(f"🧬 GENETIC RISK FACTOR (DPF {dpf:.2f}) - Exceeds risk threshold of 0.5. Family history increases risk.")
        
    elif risk_level == 'Medium Risk':
        explanations.append("⚠️ ASSESSMENT: According to the ML model probability calculation, you have MEDIUM RISK for diabetes based on these factors:")
        
        # Check for contributing factors
        if glucose > 140:
            explanations.append(f"⚠️ ELEVATED GLUCOSE ({glucose} mg/dL) - Exceeds risk threshold of 140 mg/dL. This contributes to medium risk.")
        elif glucose > 100:
            explanations.append(f"⚠️ BORDERLINE GLUCOSE ({glucose} mg/dL) - Above normal range of <100 mg/dL. Monitor closely.")
        if bp > 130:
            explanations.append(f"⚠️ ELEVATED BLOOD PRESSURE ({bp} mmHg) - Exceeds risk threshold of 130 mmHg. This contributes to medium risk.")
        if bmi > 30:
            explanations.append(f"⚠️ OBESITY (BMI {bmi:.1f}) - Exceeds risk threshold of 30. This increases diabetes risk.")
        elif bmi > 25:
            explanations.append(f"⚠️ OVERWEIGHT (BMI {bmi:.1f}) - Above healthy range of 18.5-25. This moderately increases risk.")
        if age > 60:
            explanations.append(f"📊 AGE FACTOR ({age} years) - Exceeds risk threshold of 60. Age contributes to medium risk.")
        if dpf > 0.5:
            explanations.append(f"🧬 GENETIC FACTOR (DPF {dpf:.2f}) - Exceeds risk threshold of 0.5. Family history contributes to risk.")
        
    else:  # Low Risk
        explanations.append("✅ ASSESSMENT: According to the ML model probability calculation, you have LOW RISK for diabetes based on these factors:")
        
        # Positive factors
        if glucose <= 140:
            explanations.append(f"✅ GLUCOSE LEVEL ({glucose} mg/dL) - Below risk threshold of 140 mg/dL. This supports low diabetes risk.")
        if bp <= 130:
            explanations.append(f"✅ BLOOD PRESSURE ({bp} mmHg) - Below risk threshold of 130 mmHg. This supports low diabetes risk.")
        if 18.5 <= bmi <= 30:
            explanations.append(f"✅ HEALTHY BMI ({bmi:.1f}) - Within healthy range (18.5-30). This supports low diabetes risk.")
        if age <= 60:
            explanations.append(f"✅ AGE FACTOR ({age} years) - Below risk threshold of 60. Younger age supports low risk.")
        if dpf <= 0.5:
            explanations.append(f"✅ GENETIC FACTOR (DPF {dpf:.2f}) - Below risk threshold of 0.5. Lower genetic risk.")
    
    # Overall model explanation
    explanations.append(f"🎯 ML MODEL ANALYSIS: The machine learning algorithm analyzes all your health factors together to calculate diabetes risk probability. Your result: {risk_level}.")
    
    return explanations

# ========================================
# STEP 5: 30-DAY HEALTH PLAN
# ========================================

def generate_30_day_plan(risk_level, input_values):
    """
    Generate simple 30-day plan based on health values
    NO medical claims - only general wellness suggestions
    """
    glucose = float(input_values.get('glucose', 100))
    bp = float(input_values.get('bloodPressure', 80))
    bmi = float(input_values.get('bmi', 25))
    
    plan = "30-Day Wellness Plan:\n\n"
    
    # High glucose → diet focus
    if glucose > 100:
        plan += "🍎 DIET (Week 1-2): Reduce sugary foods, eat more vegetables and whole grains\n"
        plan += "📊 MONITORING (Week 3-4): Track your meals and blood sugar patterns\n"
    
    # High BP → walking + salt reduction
    if bp > 80:
        plan += "🚶 EXERCISE (Week 1-2): Start with 20-minute daily walks\n"
        plan += "🧂 NUTRITION (Week 3-4): Reduce salt intake, increase potassium-rich foods\n"
    
    # High BMI → exercise advice
    if bmi > 25:
        plan += "💪 FITNESS (Week 1-2): Add strength training 2x per week\n"
        plan += "⚖️ WEIGHT (Week 3-4): Focus on portion control and regular weigh-ins\n"
    
    # General wellness for all
    plan += "😴 LIFESTYLE: Aim for 7-8 hours sleep, manage stress with relaxation\n"
    plan += "🩺 CHECKUP: Schedule regular health monitoring with your doctor\n"
    
    plan += "\n⚠️ Note: These are general wellness suggestions, not medical advice."
    
    return plan

# ========================================
# STEP 6: FRONTEND - SIMPLE HTML
# ========================================

@app.route('/')
def home():
    """Beautiful modern HTML frontend with React-style design"""
    return render_template_string("""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Disease Risk Prediction System</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #fef2f2 0%, #fce7e7 50%, #fecaca 100%);
            min-height: 100vh;
            color: #374151;
            line-height: 1.6;
            scroll-behavior: smooth;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        /* Header */
        .header {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 24px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            border: 1px solid rgba(239, 68, 68, 0.1);
        }
        
        .header-content {
            display: flex;
            align-items: center;
            gap: 16px;
        }
        
        .header-icon {
            width: 48px;
            height: 48px;
            background: #dc2626;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            box-shadow: 0 4px 12px rgba(220, 38, 38, 0.3);
        }
        
        .header-text h1 {
            font-size: 28px;
            font-weight: 700;
            color: #dc2626;
            margin-bottom: 4px;
        }
        
        .header-text p {
            color: #6b7280;
            font-size: 14px;
        }
        
        /* Main Content */
        .main-content {
            display: grid;
            grid-template-columns: 2fr 1fr;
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
        
        .card-title {
            font-size: 18px;
            font-weight: 600;
            color: #1f2937;
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .card-icon {
            width: 20px;
            height: 20px;
            color: #dc2626;
        }
        
        /* Form Styles */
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
        
        .form-group input:hover {
            border-color: #d1d5db;
        }
        
        /* Button Styles */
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
            text-decoration: none;
        }
        
        .btn-primary {
            background: #dc2626;
            color: white;
            box-shadow: 0 4px 12px rgba(220, 38, 38, 0.3);
        }
        
        .btn-primary:hover {
            background: #b91c1c;
            transform: translateY(-2px);
            box-shadow: 0 6px 16px rgba(220, 38, 38, 0.4);
        }
        
        .btn-primary:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }
        
        .btn-secondary {
            background: #f3f4f6;
            color: #374151;
            border: 1px solid #d1d5db;
        }
        
        .btn-secondary:hover {
            background: #e5e7eb;
        }
        
        /* Results */
        .results {
            margin-top: 24px;
            padding: 20px;
            border-radius: 12px;
            border-left: 4px solid #dc2626;
            transition: all 0.3s ease;
            animation: slideInUp 0.5s ease-out;
        }
        
        @keyframes slideInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .results.low {
            background: linear-gradient(135deg, #f0fdf4, #dcfce7);
            border-left-color: #22c55e;
        }
        
        .results.medium {
            background: linear-gradient(135deg, #fffbeb, #fef3c7);
            border-left-color: #f59e0b;
        }
        
        .results.high {
            background: linear-gradient(135deg, #fef2f2, #fecaca);
            border-left-color: #ef4444;
        }
        
        .risk-percentage {
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 8px;
            animation: countUp 0.8s ease-out;
        }
        
        @keyframes countUp {
            from {
                opacity: 0;
                transform: scale(0.8);
            }
            to {
                opacity: 1;
                transform: scale(1);
            }
        }
        
        .risk-level {
            font-size: 18px;
            font-weight: 600;
            margin-bottom: 12px;
        }
        
        .risk-reasons {
            font-size: 14px;
            color: #6b7280;
        }
        
        /* Chat Styles */
        .chat-container {
            height: 400px;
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
            max-width: 80%;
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
        
        .chat-input:focus {
            outline: none;
            border-color: #dc2626;
        }
        
        /* Loading Animation */
        .loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            border-top-color: white;
            animation: spin 1s ease-in-out infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .main-content {
                grid-template-columns: 1fr;
            }
            
            .form-grid {
                grid-template-columns: 1fr;
            }
            
            .header-content {
                flex-direction: column;
                text-align: center;
            }
        }
        
        /* Disclaimer */
        .disclaimer {
            margin-top: 24px;
            padding: 16px;
            background: rgba(251, 191, 36, 0.1);
            border: 1px solid rgba(251, 191, 36, 0.2);
            border-radius: 8px;
            font-size: 12px;
            color: #92400e;
        }
        
        /* Health Plan Button */
        .health-plan-button {
            margin-top: 20px;
            text-align: center;
        }
        
        .btn-health-plan {
            background: linear-gradient(135deg, #10b981, #059669);
            color: white;
            padding: 12px 24px;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            font-size: 14px;
            cursor: pointer;
            transition: all 0.2s ease;
            box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
        }
        
        .btn-health-plan:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 16px rgba(16, 185, 129, 0.4);
        }
        
        .btn-health-plan:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }
        
        /* Health Plan Display */
        .health-plan-display {
            margin-top: 20px;
            padding: 20px;
            background: #f8f9fa;
            border-radius: 10px;
            display: none;
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <div class="header-content">
                <div class="header-icon">❤️</div>
                <div class="header-text">
                    <h1>Disease Risk Prediction System</h1>
                    <p>AI-powered health risk assessment with ML predictions</p>
                </div>
            </div>
        </div>
        
        <!-- Main Content -->
        <div class="main-content">
            <!-- Left Column: Form and Results -->
            <div>
                <!-- Health Assessment Form -->
                <div class="card">
                    <h2 class="card-title">
                        <span class="card-icon">📋</span>
                        Health Assessment
                    </h2>
                    
                    <form id="healthForm">
                        <div class="form-grid">
                            <div class="form-group">
                                <label for="pregnancies">Pregnancies</label>
                                <input type="number" id="pregnancies" min="0" max="20" placeholder="e.g., 2 (0 if not applicable)">
                            </div>
                            
                            <div class="form-group">
                                <label for="glucose">Glucose (mg/dL)</label>
                                <input type="number" id="glucose" min="50" max="300" placeholder="e.g., 120 (fasting blood glucose)">
                            </div>
                            
                            <div class="form-group">
                                <label for="bloodPressure">Blood Pressure (mmHg)</label>
                                <input type="number" id="bloodPressure" min="40" max="200" placeholder="e.g., 80 (diastolic pressure)">
                            </div>
                            
                            <div class="form-group">
                                <label for="skinThickness">Skin Thickness (mm)</label>
                                <input type="number" id="skinThickness" min="0" max="100" placeholder="e.g., 25 (triceps skinfold)">
                            </div>
                            
                            <div class="form-group">
                                <label for="insulin">Insulin (µU/mL)</label>
                                <input type="number" id="insulin" min="0" max="500" placeholder="e.g., 85 (2-hour serum insulin)">
                            </div>
                            
                            <div class="form-group">
                                <label for="bmi">BMI</label>
                                <input type="number" id="bmi" min="10" max="50" step="0.1" placeholder="e.g., 24.5 (Body Mass Index)">
                            </div>
                            
                            <div class="form-group">
                                <label for="diabetesPedigreeFunction">Diabetes Pedigree Function</label>
                                <input type="number" id="diabetesPedigreeFunction" min="0" max="3" step="0.1" placeholder="e.g., 0.6 (family history score)">
                            </div>
                            
                            <div class="form-group">
                                <label for="age">Age (years)</label>
                                <input type="number" id="age" min="18" max="100" placeholder="e.g., 35 (your current age)">
                            </div>
                        </div>
                        
                        <button type="submit" class="btn btn-primary" id="predictBtn">
                            <span id="predictText">Predict Risk</span>
                            <div id="predictLoading" class="loading" style="display: none;"></div>
                        </button>
                    </form>
                </div>
                
                <!-- Results -->
                <div id="results" class="card results" style="display: none;">
                    <h3 class="card-title" style="color: #dc2626;">
                        Prediction Results
                    </h3>
                    <div id="risk-display"></div>
                </div>
            </div>
            
            <!-- Right Column: Chatbot -->
            <div>
                <div class="card">
                    <h3 class="card-title">
                        <span class="card-icon">💬</span>
                        Health Assistant
                    </h3>
                    
                    <div class="chat-container">
                        <div class="chat-messages" id="chatMessages">
                            <div class="chat-message bot">
                                <strong>Health Assistant:</strong><br>
                                Hello! I'm your AI health assistant. Complete the health assessment above, then ask me questions like:
                                <br><br>
                                • "Why is my risk high?"<br>
                                • "What should I improve?"<br>
                                • "Is my BP causing risk?"<br>
                                • "Give me a 30-day plan"
                            </div>
                        </div>
                        
                        <div class="chat-input-container">
                            <input type="text" id="chatInput" class="chat-input" placeholder="Ask about your health assessment...">
                            <button onclick="askChatbot()" class="btn btn-primary" id="chatBtn">
                                <span id="chatText">Ask</span>
                                <div id="chatLoading" class="loading" style="display: none;"></div>
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Disclaimer -->
        <div class="disclaimer">
            <strong>⚠️ Medical Disclaimer:</strong> This application is for educational purposes only and not a medical diagnosis. 
            Always consult qualified healthcare professionals for medical concerns and decisions.
        </div>
    </div>
    
    <script>
        let lastPrediction = null;
        
        // Form submission
        document.getElementById('healthForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const predictBtn = document.getElementById('predictBtn');
            const predictText = document.getElementById('predictText');
            const predictLoading = document.getElementById('predictLoading');
            
            // Show loading
            predictBtn.disabled = true;
            predictText.style.display = 'none';
            predictLoading.style.display = 'inline-block';
            
            const formData = {
                pregnancies: document.getElementById('pregnancies').value || 0,
                glucose: document.getElementById('glucose').value || 100,
                bloodPressure: document.getElementById('bloodPressure').value || 80,
                skinThickness: document.getElementById('skinThickness').value || 20,
                insulin: document.getElementById('insulin').value || 80,
                bmi: document.getElementById('bmi').value || 25,
                diabetesPedigreeFunction: document.getElementById('diabetesPedigreeFunction').value || 0.5,
                age: document.getElementById('age').value || 30
            };
            
            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify(formData)
                });
                
                const result = await response.json();
                lastPrediction = {
                    risk_level: result.risk_level,
                    risk_percentage: result.risk_percentage,
                    main_reasons: result.main_reasons,
                    input_values: formData
                };
                
                // Display results
                const resultsDiv = document.getElementById('results');
                const riskDisplay = document.getElementById('risk-display');
                
                // Determine CSS class based on risk level
                let riskClass = 'low';
                if (result.risk_level === 'High Risk') {
                    riskClass = 'high';
                } else if (result.risk_level === 'Medium Risk') {
                    riskClass = 'medium';
                }
                
                resultsDiv.className = `card results ${riskClass}`;
                resultsDiv.style.display = 'block';
                
                const riskColor = riskClass === 'high' ? '#ef4444' : 
                                 riskClass === 'medium' ? '#f59e0b' : '#22c55e';
                
                riskDisplay.innerHTML = `
                    <div class="risk-percentage" style="color: ${riskColor}; font-size: 2.5rem;">
                        ${result.risk_percentage}%
                    </div>
                    <div class="risk-level" style="color: ${riskColor};">
                        ${result.risk_level}
                    </div>
                    <div class="risk-reasons">
                        <strong>Main Factors:</strong> ${result.main_reasons.length > 0 ? result.main_reasons.join(', ') : 'No significant risk factors identified'}
                    </div>
                `;
                
                // Add success message to chat
                addChatMessage('bot', `✅ Health assessment complete! According to the ML model, you have ${result.risk_level} (${result.risk_percentage}% probability). Ask me questions about your results!`);
                
                // Add health plan button
                addHealthPlanButton(result.risk_level, formData);
                
                // Load risk explanations only
                loadRiskExplanations(formData, result.risk_level);
                
                // Smooth scroll to results section
                setTimeout(() => {
                    document.getElementById('results').scrollIntoView({
                        behavior: 'smooth',
                        block: 'center'
                    });
                }, 300); // Small delay to ensure results are rendered
                
            } catch (error) {
                addChatMessage('bot', `❌ Prediction failed: ${error.message}`);
            } finally {
                // Hide loading
                predictBtn.disabled = false;
                predictText.style.display = 'inline';
                predictLoading.style.display = 'none';
            }
        });
        
        // Chat functionality
        async function askChatbot() {
            const chatInput = document.getElementById('chatInput');
            const question = chatInput.value.trim();
            if (!question) return;
            
            const chatBtn = document.getElementById('chatBtn');
            const chatText = document.getElementById('chatText');
            const chatLoading = document.getElementById('chatLoading');
            
            // Show loading
            chatBtn.disabled = true;
            chatText.style.display = 'none';
            chatLoading.style.display = 'inline-block';
            
            // Add user message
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
                // Hide loading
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
                messageDiv.innerHTML = `<strong>Health Assistant:</strong><br>${message.replace(/\\n/g, '<br>')}`;
            }
            
            chatMessages.appendChild(messageDiv);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }
        
        // Enter key support for chat
        document.getElementById('chatInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                askChatbot();
            }
        });
        
        // Add health plan button to results
        function addHealthPlanButton(riskLevel, inputValues) {
            const resultsDiv = document.getElementById('results');
            
            const buttonHTML = `
                <div class="health-plan-button">
                    <button onclick="showHealthPlan('${riskLevel}', ${JSON.stringify(inputValues).replace(/"/g, '&quot;')})" 
                            class="btn-health-plan" id="healthPlanBtn">
                        📅 Get My 30-Day Health Improvement Plan
                    </button>
                </div>
                <div id="healthPlanDisplay" class="health-plan-display"></div>
            `;
            
            resultsDiv.insertAdjacentHTML('beforeend', buttonHTML);
        }
        
        // Show health plan when button is clicked
        async function showHealthPlan(riskLevel, inputValues) {
            const healthPlanBtn = document.getElementById('healthPlanBtn');
            const healthPlanDisplay = document.getElementById('healthPlanDisplay');
            
            // Show loading state
            healthPlanBtn.disabled = true;
            healthPlanBtn.innerHTML = '⏳ Loading Your Plan...';
            
            try {
                const response = await fetch('/health-plan', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        risk_level: riskLevel,
                        input_values: inputValues
                    })
                });
                
                const planData = await response.json();
                displayHealthPlanInDiv(planData, healthPlanDisplay);
                
                // Update button and show plan
                healthPlanBtn.innerHTML = '✅ Plan Generated!';
                healthPlanDisplay.style.display = 'block';
                
                // Scroll to plan
                healthPlanDisplay.scrollIntoView({
                    behavior: 'smooth',
                    block: 'center'
                });
                
            } catch (error) {
                console.error('Failed to load health plan:', error);
                healthPlanBtn.innerHTML = '❌ Failed to Load Plan';
            } finally {
                setTimeout(() => {
                    healthPlanBtn.disabled = false;
                    if (healthPlanBtn.innerHTML === '✅ Plan Generated!') {
                        healthPlanBtn.innerHTML = '📅 View Plan Again';
                    } else if (healthPlanBtn.innerHTML === '❌ Failed to Load Plan') {
                        healthPlanBtn.innerHTML = '📅 Try Again';
                    }
                }, 2000);
            }
        }
        
        // Display health plan in the designated div
        function displayHealthPlanInDiv(planData, container) {
            const planHTML = `
                <h4 style="color: #dc2626; margin-bottom: 15px; text-align: center;">📅 Your Personalized 30-Day Health Improvement Plan</h4>
                
                <div style="margin: 15px 0; padding: 15px; background: white; border-radius: 8px; border-left: 4px solid #dc2626;">
                    <h5 style="color: #dc2626; margin-bottom: 10px;">📅 Week 1: Foundation</h5>
                    <p style="white-space: pre-line; font-size: 14px; line-height: 1.5;">${planData.week1}</p>
                </div>
                
                <div style="margin: 15px 0; padding: 15px; background: white; border-radius: 8px; border-left: 4px solid #dc2626;">
                    <h5 style="color: #dc2626; margin-bottom: 10px;">🥗 Week 2: Nutrition Focus</h5>
                    <p style="white-space: pre-line; font-size: 14px; line-height: 1.5;">${planData.week2}</p>
                </div>
                
                <div style="margin: 15px 0; padding: 15px; background: white; border-radius: 8px; border-left: 4px solid #dc2626;">
                    <h5 style="color: #dc2626; margin-bottom: 10px;">💪 Week 3: Physical Activity</h5>
                    <p style="white-space: pre-line; font-size: 14px; line-height: 1.5;">${planData.week3}</p>
                </div>
                
                <div style="margin: 15px 0; padding: 15px; background: white; border-radius: 8px; border-left: 4px solid #dc2626;">
                    <h5 style="color: #dc2626; margin-bottom: 10px;">📊 Week 4: Monitoring & Consistency</h5>
                    <p style="white-space: pre-line; font-size: 14px; line-height: 1.5;">${planData.week4}</p>
                </div>
                
                <div style="margin-top: 20px; text-align: center;">
                    <button style="background: #dc2626; color: white; border: none; padding: 12px 24px; border-radius: 8px; font-weight: 600; cursor: pointer; box-shadow: 0 4px 12px rgba(220, 38, 38, 0.3); transition: transform 0.2s;" 
                            onmouseover="this.style.transform='translateY(-2px)'; this.style.background='#b91c1c'" 
                            onmouseout="this.style.transform='translateY(0px)'; this.style.background='#dc2626'"
                            onclick="window.print()">
                        📋 View Full Plan
                    </button>
                </div>
                
                <div style="margin-top: 15px; padding: 10px; background: #fff3cd; border-radius: 5px; font-size: 12px; color: #856404; text-align: center;">
                    <strong>⚠️ Disclaimer:</strong> This application is for educational purposes only and not a medical diagnosis. Always consult healthcare professionals for medical advice.
                </div>
            `;
            
            container.innerHTML = planHTML;
        }
        
        // FEATURE 3: Load risk explanations
        async function loadRiskExplanations(inputValues, riskLevel) {
            try {
                const response = await fetch('/risk-explanation', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        input_values: inputValues,
                        risk_level: riskLevel
                    })
                });
                
                const explanationData = await response.json();
                displayRiskExplanations(explanationData.explanations);
                
            } catch (error) {
                console.error('Failed to load risk explanations:', error);
            }
        }
        
        function displayRiskExplanations(explanations) {
            const resultsDiv = document.getElementById('results');
            
            let explanationHTML = `
                <div style="margin-top: 30px; padding: 20px; background: #f8f9fa; border-radius: 10px;">
                    <h4 style="color: #dc2626; margin-bottom: 15px;">🔍 Why is this risk predicted?</h4>
            `;
            
            explanations.forEach((explanation, index) => {
                const bgColor = explanation.includes('🚨') ? '#fef2f2' : 
                               explanation.includes('⚠️') ? '#fffbeb' : '#f0f9ff';
                const borderColor = explanation.includes('🚨') ? '#ef4444' : 
                                   explanation.includes('⚠️') ? '#f59e0b' : '#3b82f6';
                
                explanationHTML += `
                    <div style="margin: 10px 0; padding: 12px; background: ${bgColor}; border-radius: 8px; border-left: 3px solid ${borderColor}; font-size: 14px;">
                        ${explanation}
                    </div>
                `;
            });
            
            explanationHTML += `
                    <div style="margin-top: 15px; padding: 10px; background: #fff3cd; border-radius: 5px; font-size: 12px; color: #856404;">
                        <strong>⚠️ Disclaimer:</strong> This application is for educational purposes only and not a medical diagnosis. Always consult healthcare professionals for medical advice.
                    </div>
                </div>
            `;
            
            resultsDiv.insertAdjacentHTML('beforeend', explanationHTML);
        }
    </script>
</body>
</html>
    """)

# ========================================
# STEP 7: STABILITY & ERROR HANDLING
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
# APPLICATION STARTUP
# ========================================

if __name__ == '__main__':
    print("🚀 DISEASE RISK PREDICTION SYSTEM")
    print("=" * 50)
    print("📚 College Placement Ready ML Project")
    print("🎯 All Requirements Fulfilled:")
    print("✅ STEP 1: Data handling (diabetes.csv)")
    print("✅ STEP 2: ML Model (Random Forest)")
    print("✅ STEP 3: Flask Backend (exact endpoints)")
    print("✅ STEP 4: Rule-based chatbot (NO OpenAI)")
    print("✅ STEP 5: 30-day health plan")
    print("✅ STEP 6: Simple HTML frontend")
    print("✅ STEP 7: Error handling & stability")
    print("=" * 50)
    
    # Load or train model
    load_model()
    
    print(f"\n🌐 Starting Flask server...")
    print(f"📱 Open browser: http://localhost:5000")
    print(f"🔧 API Endpoints:")
    print(f"   POST /predict - Disease risk prediction")
    print(f"   POST /chat - Rule-based chatbot")
    print(f"🛑 Press Ctrl+C to stop")
    
    # Run Flask app
    app.run(host='0.0.0.0', port=5000, debug=True)