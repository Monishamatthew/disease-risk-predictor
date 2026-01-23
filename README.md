# Disease Risk Prediction System

A comprehensive, AI-powered web application that leverages machine learning to assess disease risk based on user health data, lifestyle factors, and symptoms. This decision-support system provides personalized health insights to facilitate informed discussions with healthcare providers.

## 📋 Description

The Disease Risk Prediction System is an advanced health assessment tool that combines modern web technology with machine learning algorithms to analyze user-provided health data and generate personalized risk assessments. The system focuses on diabetes risk prediction while providing insights into overall health status.

### Key Features:
- **AI-Powered Analysis**: Uses Logistic Regression model with 77.9% accuracy
- **Comprehensive Data Collection**: 15+ health metrics including vital signs, lab values, and lifestyle factors
- **Real-Time Risk Assessment**: Instant feedback with confidence levels and risk categorization
- **Personalized Recommendations**: Tailored health advice based on identified risk factors
- **Professional UI/UX**: Modern, responsive design with intuitive user experience
- **Decision Support Framework**: Clear distinction between support system and medical advice

## 📊 Dataset

The system is trained on and utilizes the **Pima Indians Diabetes Dataset**, a well-known benchmark dataset in medical machine learning:

### Dataset Characteristics:
- **Source**: National Institute of Diabetes and Digestive and Kidney Diseases
- **Samples**: 768 female patients of Pima Indian heritage
- **Features**: 8 medical predictor variables
- **Target**: Binary diabetes outcome (0 = No Diabetes, 1 = Diabetes)

### Features Used:
1. **Pregnancies**: Number of pregnancies
2. **Glucose**: Plasma glucose concentration (mg/dL)
3. **BloodPressure**: Diastolic blood pressure (mmHg)
4. **SkinThickness**: Triceps skin fold thickness (mm)
5. **Insulin**: 2-Hour serum insulin (mu U/ml)
6. **BMI**: Body mass index (weight in kg/(height in m)^2)
7. **DiabetesPedigreeFunction**: Diabetes pedigree function
8. **Age**: Age in years

### Data Processing:
- **StandardScaler**: Feature normalization for model consistency
- **Train-Test Split**: 80% training, 20% testing
- **Cross-Validation**: 5-fold validation for model robustness
- **Feature Engineering**: BMI calculation and risk factor mapping

## 🛠️ Tech Stack

### Frontend Technologies:
- **React 18**: Modern, component-based UI framework
- **Vite**: Fast development and optimized build tool
- **TailwindCSS**: Utility-first CSS framework with custom health-themed palette
- **Lucide React**: Comprehensive icon library
- **Recharts**: Data visualization and charting library

### Backend/ML Technologies:
- **Python**: Machine learning model development
- **Scikit-learn**: ML algorithms and data preprocessing
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing
- **Joblib/Pickle**: Model serialization and storage
- **Matplotlib/Seaborn**: Data visualization and model interpretation

### Development Tools:
- **ESLint**: Code quality and consistency
- **PostCSS**: CSS processing and optimization
- **Autoprefixer**: Cross-browser compatibility

### Model Architecture:
- **Algorithm**: Logistic Regression with balanced class weights
- **Accuracy**: 77.9% on test dataset
- **Features**: 8 standardized medical predictors
- **Output**: Binary classification with probability scores

## 🚀 How to Run

### Prerequisites:
- **Node.js** (version 16 or higher)
- **npm** or **yarn** package manager
- **Python** (version 3.8 or higher) for ML components
- **Git** for version control

### Installation Steps:

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/disease-risk-predictor.git
   cd disease-risk-predictor
   ```

2. **Install Frontend Dependencies**:
   ```bash
   npm install
   ```

3. **Install Python Dependencies** (for ML components):
   ```bash
   pip install -r requirements.txt
   ```

4. **Start Development Server**:
   ```bash
   npm run dev
   ```

5. **Open Browser**:
   Navigate to `http://localhost:5174` (or URL shown in terminal)

### Available Scripts:
```bash
npm run dev        # Start development server
npm run build      # Build for production
npm run preview    # Preview production build
npm run lint       # Run code quality checks
```

### Model Training (Optional):
```bash
python train_model.py              # Train logistic regression model
python evaluate_model.py          # Evaluate model performance
python save_best_model.py         # Save trained model
python feature_importance_analysis.py  # Analyze feature importance
```

## 📁 Project Structure

```
disease-risk-predictor/
├── 📂 src/                          # Frontend source code
│   ├── 📂 components/
│   │   ├── SymptomForm.jsx          # Main health assessment form
│   │   └── RiskResults.jsx          # Results display component
│   ├── 📂 utils/
│   │   ├── predictionService.js     # ML prediction service
│   │   └── riskCalculator.js        # Risk calculation algorithms
│   ├── 📂 ml/
│   │   └── DiabetesPredictor.js     # ML model interface
│   ├── App.jsx                      # Main application component
│   ├── main.jsx                     # React entry point
│   └── index.css                    # Global styles
├── 📂 public/                       # Static assets
├── 📂 python-models/                # ML model files
│   ├── logistic_regression_model.pkl # Trained model
│   ├── standard_scaler.pkl          # Feature scaler
│   └── model_metadata.json          # Model information
├── 📄 *.py                         # Python ML scripts
├── 📄 index.html                    # HTML template
├── 📄 package.json                  # Node.js dependencies
├── 📄 requirements.txt               # Python dependencies
└── 📄 README.md                     # This file
```

## ⚖️ Ethics and Responsible Use

### Ethical Considerations:

**🚨 Medical Disclaimer**:
- This is a **decision-support system, not medical advice**
- Results should **never replace professional medical consultation**
- Always consult qualified healthcare providers for health concerns
- Use results as starting points for discussions with medical professionals

**🔒 Data Privacy and Security**:
- **No personal data storage**: All calculations happen client-side
- **No data transmission**: Health information never leaves the browser
- **Local processing only**: ML models run entirely in the user's browser
- **No tracking or analytics**: User health data is never collected or monitored

**⚖️ Fairness and Bias**:
- **Dataset Limitations**: Trained on Pima Indian female population (may not generalize to all demographics)
- **Geographic Bias**: Model may not be accurate for all ethnic groups
- **Gender Considerations**: Original dataset limited to female patients
- **Age Range**: Most effective for adult populations (18+ years)

**🎯 Intended Use**:
- **Educational Purpose**: Health awareness and risk factor education
- **Screening Support**: Initial health assessment before professional consultation
- **Lifestyle Guidance**: General health improvement recommendations
- **Discussion Facilitation**: Structured conversations with healthcare providers

**❌ Prohibited Uses**:
- **Medical Diagnosis**: Never use for self-diagnosis or diagnosing others
- **Treatment Decisions**: Do not use for medical treatment planning
- **Emergency Situations**: Not suitable for acute medical emergencies
- **Professional替代**: Cannot replace medical professional judgment
- **Insurance/Employment**: Never use for insurance underwriting or employment decisions

**🔍 Transparency Requirements**:
- **Model Limitations**: Clearly communicate accuracy bounds and uncertainty
- **Confidence Intervals**: Always show prediction confidence levels
- **Risk Factor Explanation**: Provide clear reasons for risk assessments
- **Alternative Options**: Encourage seeking multiple medical opinions

**📱 User Responsibility**:
- **Honest Input**: Provide accurate and complete health information
- **Professional Consultation**: Always discuss results with healthcare providers
- **Follow-Up Care**: Seek appropriate medical follow-up based on risk levels
- **Regular Monitoring**: Continue regular health check-ups and screenings

**🌍 Global Health Considerations**:
- **Cultural Sensitivity**: Health risks vary across different populations
- **Access to Care**: Results should not replace access to healthcare services
- **Health Equity**: Tool should not create or exacerbate health disparities
- **Resource Allocation**: Not intended for healthcare resource prioritization

**📋 Compliance and Legal**:
- **Regulatory Compliance**: Complies with health app guidelines where applicable
- **Liability Limitation**: Clear limitation of liability for medical decisions
- **User Agreement**: Implicit agreement to terms of use and limitations
- **Professional Standards**: Aligns with medical ethics and professional guidelines

### Ethical Development Practices:

**🔬 Model Development**:
- **Transparent Methodology**: Clear documentation of model development process
- **Validation Protocols**: Rigorous testing and validation procedures
- **Performance Monitoring**: Ongoing monitoring of model performance and fairness
- **Continuous Improvement**: Regular updates based on new medical research

**👥 User Protection**:
- **Informed Consent**: Clear explanation of system capabilities and limitations
- **User Education**: Comprehensive guidance on appropriate use
- **Error Handling**: Graceful handling of invalid inputs or edge cases
- **Support Resources**: Access to help and clarification resources

**🌐 Societal Impact**:
- **Health Literacy**: Improves understanding of health risk factors
- **Preventive Care**: Encourages proactive health management
- **Patient Engagement**: Facilitates informed patient-provider discussions
- **Public Health**: Supports population health awareness initiatives

---

## 🤝 Contributing

We welcome contributions that align with our ethical guidelines and improve the system's responsible use.

### Contribution Guidelines:
1. **Ethical Review**: All contributions must consider ethical implications
2. **Medical Review**: Health-related changes should involve medical professionals
3. **Testing**: Comprehensive testing including edge cases and bias detection
4. **Documentation**: Clear documentation of capabilities and limitations
5. **Privacy**: Ensure no user data collection or transmission

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Medical Community**: For guidance on responsible health application development
- **ML Research Community**: For advances in interpretable machine learning
- **Open Source Contributors**: For the tools and frameworks that make this project possible
- **Healthcare Professionals**: For insights into responsible health technology

## 📞 Support

For questions about ethical use, reporting concerns, or technical issues:
- 📧 **Ethics Concerns**: ethics@project-email.com
- 🐛 **Technical Issues**: Open an issue in the repository
- 💡 **Feature Requests**: Discuss in repository discussions

---

**⚠️ IMPORTANT REMINDER**: This system is designed to support, not replace, professional medical care. Always consult qualified healthcare providers for medical decisions.
