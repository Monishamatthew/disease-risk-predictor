# Disease Risk Prediction Backend API

A complete Machine Learning backend for disease risk prediction using real trained models.

## 🚀 Overview

This backend provides a RESTful API for disease risk prediction using:
- **Real ML Models**: Trained Random Forest classifier (75.32% accuracy)
- **Real Dataset**: Pima Indians Diabetes Dataset
- **Professional Framework**: Flask with comprehensive validation
- **Production Ready**: Error handling, logging, and input validation

## 📊 Model Performance

- **Best Model**: Random Forest Classifier
- **Accuracy**: 75.32%
- **Dataset**: 768 samples, 8 features
- **Target**: Diabetes prediction (binary classification)

### Model Comparison:
- **Random Forest**: 75.32% accuracy ⭐ (Selected)
- **Logistic Regression**: 72.73% accuracy

## 🛠️ Technology Stack

- **Python 3.8+**
- **Flask** - Web framework
- **Scikit-learn** - Machine learning
- **Pandas** - Data processing
- **Joblib** - Model persistence
- **NumPy** - Numerical computing

## 📁 Project Structure

```
backend/
├── app.py                 # Flask API server
├── model_training.py      # ML model training script
├── test_api.py           # API testing script
├── requirements.txt      # Python dependencies
├── model.pkl            # Trained ML model
├── scaler.pkl           # Feature scaler
├── model_metadata.pkl   # Model metadata
└── README.md            # This file
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Train the Model (First Time Only)
```bash
python model_training.py
```

### 3. Start the API Server
```bash
python app.py
```

The server will start on `http://localhost:5000`

### 4. Test the API
```bash
python test_api.py
```

## 📡 API Endpoints

### Health Check
```
GET /health
```

Response:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "scaler_loaded": true
}
```

### Disease Risk Prediction
```
POST /predict
```

Request Body:
```json
{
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
```

Response:
```json
{
  "prediction": 0,
  "risk_percentage": 6.0,
  "risk_level": "Low",
  "risk_factors": [],
  "recommendations": [
    "Maintain current healthy lifestyle",
    "Continue regular medical check-ups",
    "Stay physically active",
    "Monitor health periodically"
  ],
  "model_info": {
    "model_type": "RandomForestClassifier",
    "features_used": ["Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "DiabetesPedigreeFunction", "Age"],
    "confidence": 0.06
  }
}
```

## 🔧 Input Validation

### Required Fields
- `age` (0-120): Age in years
- `gender` (male/female/other): Gender
- `height` (50-250): Height in cm
- `weight` (20-300): Weight in kg
- `bloodPressure` (60-200): Blood pressure in mmHg
- `bloodSugar` (50-500): Blood sugar in mg/dL
- `cholesterol` (100-400): Cholesterol in mg/dL
- `heartRate` (40-200): Heart rate in bpm
- `temperature` (95.0-104.0): Temperature in °F
- `oxygenSaturation` (70-100): Oxygen saturation in %
- `smoking` (never/former/current): Smoking status
- `alcohol` (none/occasional/moderate/heavy): Alcohol consumption
- `exercise` (none/light/moderate/frequent/regular): Exercise frequency
- `familyHistory` (none/diabetes/cardiovascular/multiple): Family medical history
- `symptoms` (array): List of symptoms

## 📊 Risk Levels

- **Low** (< 30%): Minimal risk factors
- **Medium** (30-70%): Moderate risk factors
- **High** (> 70%): Significant risk factors

## 🤖 Machine Learning Pipeline

### 1. Data Collection
- **Dataset**: Pima Indians Diabetes Dataset
- **Samples**: 768 female patients
- **Features**: 8 medical predictors

### 2. Data Preprocessing
- **Missing Values**: Replaced with median
- **Feature Scaling**: StandardScaler applied
- **Train/Test Split**: 80/20 stratified split

### 3. Model Training
- **Algorithms**: Logistic Regression, Random Forest
- **Cross-Validation**: 5-fold validation
- **Hyperparameter Tuning**: Default parameters with balanced class weights

### 4. Model Evaluation
- **Metrics**: Accuracy, Precision, Recall, F1-score
- **Confusion Matrix**: Detailed classification results
- **Feature Importance**: Model interpretability

## 🧪 Testing

### Automated Tests
```bash
python test_api.py
```

Test Coverage:
- ✅ Health check endpoint
- ✅ Low risk prediction
- ✅ High risk prediction
- ✅ Invalid data handling

### Manual Testing
```bash
# Test health endpoint
curl http://localhost:5000/health

# Test prediction
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"age":"25","gender":"female","height":"165","weight":"60","bloodPressure":"110","bloodSugar":"85","cholesterol":"180","heartRate":"72","temperature":"98.6","oxygenSaturation":"98","smoking":"never","alcohol":"occasional","exercise":"regular","familyHistory":"none","symptoms":[]}'
```

## 📋 Model Features

### Input Features (8):
1. **Pregnancies**: Number of pregnancies
2. **Glucose**: Plasma glucose concentration (mg/dL)
3. **BloodPressure**: Diastolic blood pressure (mmHg)
4. **SkinThickness**: Triceps skin fold thickness (mm)
5. **Insulin**: 2-Hour serum insulin (mu U/ml)
6. **BMI**: Body mass index
7. **DiabetesPedigreeFunction**: Diabetes pedigree function
8. **Age**: Age in years

### Feature Engineering:
- **BMI Calculation**: Weight / (Height/100)²
- **Risk Factor Mapping**: Family history to pedigree function
- **Symptom Integration**: Clinical indicators to medical features

## ⚠️ Important Notes

### Medical Disclaimer
- This is a **decision-support system**, not medical advice
- Always consult healthcare professionals for medical decisions
- Results should facilitate discussions with medical providers

### Model Limitations
- **Dataset Bias**: Trained on Pima Indian female population
- **Generalization**: May not apply to all demographics
- **Accuracy**: 75.32% - not 100% accurate
- **Scope**: Diabetes prediction only

### Ethical Considerations
- **Privacy**: No data storage or transmission
- **Transparency**: Clear confidence intervals shown
- **Fairness**: Acknowledged demographic limitations

## 🔧 Development

### Adding New Models
1. Update `model_training.py` with new algorithms
2. Retrain models with updated script
3. Update Flask app if needed
4. Run comprehensive tests

### Extending Features
1. Add new input fields to validation
2. Update feature engineering logic
3. Retrain models with new features
4. Update API documentation

### Performance Optimization
1. Model quantization for faster inference
2. Caching for repeated predictions
3. Load balancing for production deployment
4. Monitoring and logging

## 📞 Support

### Issues
- Check model files exist (`model.pkl`, `scaler.pkl`)
- Verify all dependencies installed
- Check server logs for errors

### Contact
- **API Issues**: Check Flask logs
- **Model Issues**: Retrain with `model_training.py`
- **Validation Issues**: Check input format

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- **Pima Indians Diabetes Dataset**: National Institute of Diabetes and Digestive and Kidney Diseases
- **Scikit-learn**: Machine learning library
- **Flask**: Web framework
- **Medical Community**: For domain expertise

---

**⚠️ IMPORTANT**: This system is designed to support, not replace, professional medical care. Always consult qualified healthcare providers.
