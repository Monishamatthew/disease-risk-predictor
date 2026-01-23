import streamlit as st
import pickle
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import plotly.graph_objects as go
import plotly.express as px
import time

# Page configuration
st.set_page_config(
    page_title="Disease Risk Prediction System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #dc2626;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .risk-low {
        background-color: #dcfce7;
        color: #166534;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #16a34a;
    }
    
    .risk-medium {
        background-color: #fef3c7;
        color: #92400e;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #d97706;
    }
    
    .risk-high {
        background-color: #fee2e2;
        color: #991b1b;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #dc2626;
    }
    
    .metric-card {
        background-color: #f8fafc;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border: 1px solid #e2e8f0;
        margin: 0.5rem 0;
    }
    
    .feature-importance {
        background-color: #fef2f2;
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #fecaca;
    }
</style>
""", unsafe_allow_html=True)

class DiabetesPredictor:
    def __init__(self):
        """Initialize the predictor with model and scaler"""
        self.model = None
        self.scaler = None
        self.model_metadata = None
        self.scaler_metadata = None
        self.features = None
        self.loaded = False
        
        # Try to load all required files
        self.load_model_files()
    
    def load_model_files(self):
        """Load model and scaler files with error handling"""
        try:
            # Load model
            with open('model.pkl', 'rb') as f:
                self.model = pickle.load(f)
            print("Model loaded successfully")
            
            # Load scaler
            with open('scaler.pkl', 'rb') as f:
                self.scaler = pickle.load(f)
            print("Scaler loaded successfully")
            
            # Load metadata
            with open('model_metadata.pkl', 'rb') as f:
                self.model_metadata = pickle.load(f)
            print("Model metadata loaded successfully")
            
            with open('scaler_metadata.pkl', 'rb') as f:
                self.scaler_metadata = pickle.load(f)
            print("Scaler metadata loaded successfully")
            
            self.features = self.model_metadata['features']
            self.loaded = True
            print("All files loaded successfully")
            
        except FileNotFoundError as e:
            print(f"File not found: {e}")
            self.loaded = False
        except Exception as e:
            print(f"Error loading files: {e}")
            self.loaded = False
    
    def preprocess(self, patient_data):
        """Preprocess patient data using the scaler"""
        if not self.loaded:
            return None
            
        # Convert to DataFrame
        df = pd.DataFrame([patient_data])
        
        # Ensure all required features are present
        for feature in self.features:
            if feature not in df.columns:
                df[feature] = 0
        
        # Select features in correct order
        df = df[self.features]
        
        # Scale the data
        scaled_data = self.scaler.transform(df)
        
        return scaled_data
    
    def predict(self, patient_data):
        """Make diabetes prediction for a single patient"""
        if not self.loaded:
            return None
            
        # Preprocess the data
        scaled_data = self.preprocess(patient_data)
        
        if scaled_data is None:
            return None
        
        # Make prediction
        prediction = self.model.predict(scaled_data)[0]
        probability = self.model.predict_proba(scaled_data)[0]
        
        return {
            'prediction': int(prediction),
            'probability_no_diabetes': float(probability[0]),
            'probability_diabetes': float(probability[1]),
            'risk_percentage': float(probability[1] * 100),
            'risk_level': 'High' if probability[1] > 0.7 else 'Medium' if probability[1] > 0.3 else 'Low',
            'model_accuracy': self.model_metadata['accuracy'],
            'model_type': self.model_metadata['model_type']
        }
    
    def get_feature_importance(self):
        """Get feature importance from the model"""
        if not self.loaded:
            return None
            
        # Get coefficients from Logistic Regression
        coefficients = self.model.coef_[0]
        
        feature_importance = pd.DataFrame({
            'Feature': self.features,
            'Coefficient': coefficients,
            'Abs_Coefficient': np.abs(coefficients)
        }).sort_values('Abs_Coefficient', ascending=False)
        
        return feature_importance

def create_gauge_chart(probability):
    """Create a gauge chart for risk probability"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = probability * 100,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Diabetes Risk Probability"},
        delta = {'reference': 50},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "#dc2626"},
            'steps': [
                {'range': [0, 30], 'color': "#dcfce7"},
                {'range': [30, 70], 'color': "#fef3c7"},
                {'range': [70, 100], 'color': "#fee2e2"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 70
            }
        }
    ))
    
    fig.update_layout(height=400)
    return fig

def create_feature_importance_chart(feature_importance):
    """Create feature importance chart"""
    if feature_importance is None:
        return None
        
    fig = px.bar(
        feature_importance.head(8),
        x='Abs_Coefficient',
        y='Feature',
        orientation='h',
        title='Feature Importance (Risk Factors)',
        color='Coefficient',
        color_continuous_scale='RdYlBu_r',
        labels={'Abs_Coefficient': 'Impact Strength'}
    )
    
    fig.update_layout(height=400, showlegend=False)
    return fig

def main():
    # Initialize predictor
    predictor = DiabetesPredictor()
    
    # Main header
    st.markdown('<h1 class="main-header">🏥 Disease Risk Prediction System</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #6b7280; margin-bottom: 2rem;">AI-powered disease risk assessment based on medical parameters</p>', unsafe_allow_html=True)
    
    # Show loading status
    if not predictor.loaded:
        st.error("🚫 Model Files Not Found")
        st.error("Please ensure the following files are in the same directory as app.py:")
        st.code("""
- model.pkl (trained Logistic Regression model)
- scaler.pkl (StandardScaler for preprocessing)
- model_metadata.pkl (model performance information)
- scaler_metadata.pkl (scaler statistics)
        """)
        st.error("Run the training scripts first to generate these files.")
        st.stop()
    else:
        st.success("✅ Model and Scaler Loaded Successfully")
        st.info(f"Model Accuracy: {predictor.model_metadata['accuracy']:.1%} | Features: {predictor.model_metadata['n_features']}")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a page", ["📝 Risk Assessment", "📊 Model Information", "🔍 About"])
    
    if page == "📝 Risk Assessment":
        risk_assessment_page(predictor)
    elif page == "📊 Model Information":
        model_info_page(predictor)
    else:
        about_page()

def risk_assessment_page(predictor):
    """Main risk assessment page"""
    if not predictor.loaded:
        st.error("🚫 Model Not Available")
        st.error("Cannot perform risk assessment without loaded model.")
        return
    
    st.header("📝 Disease Risk Assessment")
    
    # Create two columns for input form
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Patient Information")
        
        # Personal Information
        pregnancies = st.number_input("Number of Pregnancies", min_value=0, max_value=20, value=2, help="Number of times pregnant")
        age = st.number_input("Age", min_value=1, max_value=120, value=35, help="Patient age in years")
        
        st.subheader("🩺 Physical Measurements")
        glucose = st.number_input("Glucose Level", min_value=0, max_value=300, value=120, help="Plasma glucose concentration (mg/dL)")
        blood_pressure = st.number_input("Blood Pressure", min_value=0, max_value=200, value=70, help="Diastolic blood pressure (mm Hg)")
        skin_thickness = st.number_input("Skin Thickness", min_value=0, max_value=100, value=25, help="Triceps skin fold thickness (mm)")
        insulin = st.number_input("Insulin Level", min_value=0, max_value=500, value=80, help="2-Hour serum insulin (mu U/ml)")
        
    with col2:
        st.subheader("📊 Health Metrics")
        bmi = st.number_input("BMI", min_value=10.0, max_value=60.0, value=30.5, step=0.1, help="Body mass index (weight in kg/(height in m)^2)")
        diabetes_pedigree = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=2.5, value=0.4, step=0.01, help="Diabetes pedigree function")
        
        # Additional information
        st.subheader("ℹ️ Additional Information")
        
        # BMI Category
        bmi_category = "Normal" if bmi < 25 else "Overweight" if bmi < 30 else "Obese"
        st.info(f"BMI Category: {bmi_category}")
        
        # Age Group
        age_group = "Young Adult" if age < 35 else "Adult" if age < 55 else "Senior"
        st.info(f"Age Group: {age_group}")
        
        # Glucose Status
        glucose_status = "Normal" if glucose < 100 else "Prediabetes" if glucose < 126 else "Diabetes"
        st.info(f"Glucose Status: {glucose_status}")
    
    # Predict button
    st.markdown("---")
    col_center = st.columns([1, 2, 1])
    with col_center[1]:
        if st.button("🔮 Predict Diabetes Risk", type="primary", use_container_width=True):
            # Prepare patient data
            patient_data = {
                'Pregnancies': pregnancies,
                'Glucose': glucose,
                'BloodPressure': blood_pressure,
                'SkinThickness': skin_thickness,
                'Insulin': insulin,
                'BMI': bmi,
                'DiabetesPedigreeFunction': diabetes_pedigree,
                'Age': age
            }
            
            # Show loading animation
            with st.spinner("Analyzing patient data..."):
                time.sleep(1)  # Simulate processing time
                result = predictor.predict(patient_data)
            
            if result:
                # Display results
                display_prediction_results(result, predictor)
            else:
                st.error("Error making prediction. Please try again.")

def display_prediction_results(result, predictor):
    """Display prediction results"""
    # Risk level styling
    risk_class = {
        'Low': 'risk-low',
        'Medium': 'risk-medium',
        'High': 'risk-high'
    }
    
    # Main result
    st.markdown(f'<div class="{risk_class[result["risk_level"]]}">', unsafe_allow_html=True)
    st.markdown(f"### 🎯 Risk Level: {result['risk_level']}")
    st.markdown(f"**Diabetes Probability: {result['probability_diabetes']:.1%}**")
    st.markdown(f"No Diabetes Probability: {result['probability_no_diabetes']:.1%}")
    st.markdown(f"Prediction: {'🔴 Diabetes' if result['prediction'] == 1 else '🟢 No Diabetes'}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Gauge chart
    st.plotly_chart(create_gauge_chart(result['probability_diabetes']), use_container_width=True)
    
    # Detailed metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Model Accuracy", f"{result['model_accuracy']:.1%}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Confidence", f"{max(result['probability_diabetes'], result['probability_no_diabetes']):.1%}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Model Type", result['model_type'])
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Feature importance
    st.markdown("---")
    st.subheader("🔍 Key Risk Factors")
    
    feature_importance = predictor.get_feature_importance()
    if feature_importance is not None:
        # Show top risk factors
        top_risks = feature_importance.head(5)
        
        for _, row in top_risks.iterrows():
            direction = "⬆️ Increases Risk" if row['Coefficient'] > 0 else "⬇️ Decreases Risk"
            st.markdown(f"**{row['Feature']}**: {direction} ({abs(row['Coefficient']):.3f})")
        
        # Feature importance chart
        st.plotly_chart(create_feature_importance_chart(feature_importance), use_container_width=True)
    
    # Recommendations
    st.markdown("---")
    st.subheader("💡 Recommendations")
    
    if result['risk_level'] == 'High':
        st.markdown("""
        **🚨 High Risk Detected**
        - Consult a healthcare provider immediately
        - Consider comprehensive diabetes screening
        - Monitor blood glucose levels regularly
        - Implement lifestyle changes (diet, exercise)
        - Discuss medication options with your doctor
        """)
    elif result['risk_level'] == 'Medium':
        st.markdown("""
        **⚠️ Medium Risk Detected**
        - Schedule a check-up with your healthcare provider
        - Monitor blood glucose levels periodically
        - Consider dietary modifications
        - Increase physical activity
        - Maintain a healthy weight
        """)
    else:
        st.markdown("""
        **✅ Low Risk Detected**
        - Maintain healthy lifestyle habits
        - Regular health check-ups
        - Balanced diet and regular exercise
        - Monitor for any changes in health status
        - Stay informed about diabetes prevention
        """)

def model_info_page(predictor):
    """Model information page"""
    st.header("📊 Model Information")
    
    if not predictor.loaded:
        st.error("🚫 Model Not Available")
        st.error("Cannot display model information without loaded model.")
        return
    
    # Model performance
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎯 Model Performance")
        st.metric("Accuracy", f"{predictor.model_metadata['accuracy']:.1%}")
        st.metric("Type", predictor.model_metadata['model_type'])
        st.metric("Features", predictor.model_metadata['n_features'])
        st.metric("Training Date", predictor.model_metadata['training_date'])
    
    with col2:
        st.subheader("📈 Dataset Information")
        st.metric("Training Samples", predictor.scaler_metadata['training_samples'])
        st.metric("Test Samples", "154")
        st.metric("Target", "Diabetes Prediction")
        st.metric("Algorithm", "Logistic Regression")
    
    # Feature importance
    st.markdown("---")
    st.subheader("🔍 Feature Importance Analysis")
    
    feature_importance = predictor.get_feature_importance()
    if feature_importance is not None:
        st.plotly_chart(create_feature_importance_chart(feature_importance), use_container_width=True)
        
        # Feature details
        st.markdown("### Feature Descriptions")
        
        feature_descriptions = {
            'Pregnancies': 'Number of times the patient has been pregnant',
            'Glucose': 'Plasma glucose concentration after 2 hours in an oral glucose tolerance test',
            'BloodPressure': 'Diastolic blood pressure (mm Hg)',
            'SkinThickness': 'Triceps skin fold thickness (mm)',
            'Insulin': '2-Hour serum insulin (mu U/ml)',
            'BMI': 'Body mass index (weight in kg/(height in m)^2)',
            'DiabetesPedigreeFunction': 'Diabetes pedigree function (genetic risk factor)',
            'Age': 'Age of the patient (years)'
        }
        
        for feature in predictor.features:
            with st.expander(f"📋 {feature}"):
                st.write(feature_descriptions.get(feature, "Medical measurement parameter"))
                
                # Show coefficient
                coef_row = feature_importance[feature_importance['Feature'] == feature].iloc[0]
                st.write(f"**Coefficient**: {coef_row['Coefficient']:.4f}")
                st.write(f"**Impact**: {'Increases risk' if coef_row['Coefficient'] > 0 else 'Decreases risk'}")
                st.write(f"**Importance Rank**: {coef_row.name + 1}")

def about_page():
    """About page"""
    st.header("🔍 About Diabetes Risk Predictor")
    
    st.markdown("""
    ## 🏥 What is Diabetes Risk Predictor?
    
    This application uses machine learning to predict the likelihood of diabetes based on various medical parameters. 
    The model is trained on the Pima Indians Diabetes dataset and uses Logistic Regression for predictions.
    
    ## 🎯 How It Works
    
    1. **Input Collection**: Gather patient medical data including glucose levels, BMI, age, and other factors
    2. **Data Preprocessing**: Standardize the input data using the same scaler used during training
    3. **Prediction**: Use the trained Logistic Regression model to calculate diabetes probability
    4. **Risk Assessment**: Provide risk level classification and personalized recommendations
    
    ## 📊 Model Performance
    
    - **Accuracy**: 77.9%
    - **Algorithm**: Logistic Regression
    - **Features**: 8 medical parameters
    - **Training Dataset**: Pima Indians Diabetes Database
    
    ## 🔬 Medical Parameters Used
    
    The model considers the following factors:
    
    - **Pregnancies**: Number of pregnancies (for female patients)
    - **Glucose**: Blood glucose concentration (mg/dL)
    - **Blood Pressure**: Diastolic blood pressure (mm Hg)
    - **Skin Thickness**: Triceps skin fold thickness (mm)
    - **Insulin**: 2-Hour serum insulin (mu U/ml)
    - **BMI**: Body mass index
    - **Diabetes Pedigree Function**: Genetic predisposition
    - **Age**: Patient age in years
    
    ## ⚠️ Medical Disclaimer
    
    **This tool is for informational purposes only and should not replace professional medical advice.**
    
    - Always consult with healthcare providers for medical decisions
    - This is not a diagnostic tool but a risk assessment aid
    - Results should be discussed with qualified medical professionals
    - Regular medical check-ups are essential for proper health management
    
    ## 🚀 Technology Stack
    
    - **Frontend**: Streamlit
    - **Machine Learning**: Scikit-learn
    - **Data Processing**: Pandas, NumPy
    - **Visualization**: Plotly
    - **Model Persistence**: Pickle
    
    ## 📚 References
    
    - Pima Indians Diabetes Database
    - World Health Organization (WHO) Diabetes Guidelines
    - American Diabetes Association Standards
    """)
    
    # Contact information
    st.markdown("---")
    st.markdown("""
    ### 📧 Contact & Support
    
    For questions or support regarding this application:
    - Technical issues: Contact development team
    - Medical concerns: Consult healthcare professionals
    - Dataset information: Refer to original research papers
    
    **Version**: 1.0.0  
    **Last Updated**: 2024
    """)

if __name__ == "__main__":
    main()
