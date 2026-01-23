# 🏥 Disease Risk Prediction System - Streamlit Web App

A comprehensive web application for disease risk prediction using machine learning, built with Streamlit.

## 🌟 Features

### 📝 Risk Assessment
- **Interactive Form**: Easy-to-use input form for patient data
- **Real-time Prediction**: Instant disease risk assessment
- **Visual Results**: Gauge charts and probability displays
- **Risk Classification**: Low, Medium, High risk levels
- **Personalized Recommendations**: Health advice based on risk level

### 📊 Model Information
- **Performance Metrics**: Accuracy, precision, recall, F1-score
- **Feature Importance**: Visual representation of risk factors
- **Model Details**: Algorithm type and training information
- **Feature Descriptions**: Detailed explanations of medical parameters

### 🎨 User Interface
- **Modern Design**: Clean, professional medical interface
- **Responsive Layout**: Works on desktop and mobile devices
- **Interactive Charts**: Plotly visualizations for data exploration
- **Color-coded Results**: Intuitive risk level indicators

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Required packages (install automatically)

### Installation
1. **Clone or download the project**
2. **Install dependencies**:
   ```bash
   pip install -r requirements_streamlit.txt
   ```

### Running the App
1. **Simple method**:
   ```bash
   streamlit run app.py
   ```

2. **Using the run script**:
   ```bash
   python run_streamlit.py
   ```

3. **Manual method**:
   ```bash
   python -m streamlit run app.py --server.port 8501
   ```

The app will open automatically in your default browser at `http://localhost:8501`

## 📋 Required Files

Make sure these files are in the same directory as `app.py`:
- `model.pkl` - Trained Logistic Regression model
- `scaler.pkl` - StandardScaler for data preprocessing
- `model_metadata.pkl` - Model performance information
- `scaler_metadata.pkl` - Scaler statistics

## 🎯 How to Use

### 1. Risk Assessment Page
1. **Enter Patient Data**:
   - Personal information (age, pregnancies)
   - Physical measurements (glucose, blood pressure, BMI)
   - Health metrics (insulin, skin thickness, diabetes pedigree)

2. **Click "Predict Diabetes Risk"**:
   - View risk probability and classification
   - See gauge chart visualization
   - Get personalized health recommendations
   - Understand key risk factors

### 2. Model Information Page
- View model performance metrics
- Explore feature importance charts
- Learn about medical parameters
- Understand algorithm details

### 3. About Page
- Learn about the application
- Understand medical disclaimer
- View technical details
- Contact information

## 📊 Medical Parameters

| Parameter | Description | Normal Range |
|------------|-------------|--------------|
| **Pregnancies** | Number of pregnancies | 0-10 |
| **Glucose** | Plasma glucose (mg/dL) | 70-100 |
| **Blood Pressure** | Diastolic BP (mm Hg) | 60-80 |
| **Skin Thickness** | Triceps skinfold (mm) | 10-30 |
| **Insulin** | 2-Hour serum insulin (μU/mL) | 15-166 |
| **BMI** | Body Mass Index | 18.5-24.9 |
| **Diabetes Pedigree** | Genetic risk factor | 0.0-2.5 |
| **Age** | Patient age (years) | 20-80 |

## 🎨 Risk Level Classification

- **🟢 Low Risk** (< 30% probability)
  - Maintain healthy lifestyle
  - Regular check-ups recommended
  
- **🟡 Medium Risk** (30-70% probability)
  - Consult healthcare provider
  - Monitor glucose levels
  - Lifestyle modifications
  
- **🔴 High Risk** (> 70% probability)
  - Immediate medical consultation
  - Comprehensive screening
  - Active lifestyle changes

## ⚠️ Medical Disclaimer

**This application is for informational purposes only and should not replace professional medical advice.**

- Always consult healthcare providers for medical decisions
- This is not a diagnostic tool but a risk assessment aid
- Results should be discussed with qualified medical professionals
- Regular medical check-ups are essential for proper health management

## 🔧 Technical Details

### Model Architecture
- **Algorithm**: Logistic Regression
- **Accuracy**: 77.9%
- **Features**: 8 medical parameters
- **Training Dataset**: Pima Indians Diabetes Database
- **Preprocessing**: StandardScaler normalization

### Technology Stack
- **Frontend**: Streamlit 1.53.0
- **Visualization**: Plotly 6.5.2
- **Data Processing**: Pandas 2.1.4, NumPy 1.26.4
- **Machine Learning**: Scikit-learn 1.1.0
- **Model Persistence**: Pickle

### File Structure
```
project/
├── app.py                    # Main Streamlit application
├── model.pkl                 # Trained model
├── scaler.pkl                # Data scaler
├── model_metadata.pkl        # Model information
├── scaler_metadata.pkl       # Scaler information
├── run_streamlit.py          # Run script
├── requirements_streamlit.txt # Dependencies
└── README_Streamlit.md       # This file
```

## 🐛 Troubleshooting

### Common Issues

1. **"Model files not found"**
   - Ensure `model.pkl`, `scaler.pkl`, and metadata files are present
   - Run training scripts to generate model files

2. **"Missing package" errors**
   - Install requirements: `pip install -r requirements_streamlit.txt`
   - Check Python version compatibility

3. **"Port already in use"**
   - Change port: `streamlit run app.py --server.port 8502`
   - Or stop existing Streamlit processes

4. **"Browser not opening"**
   - Manually navigate to `http://localhost:8501`
   - Check firewall settings

### Performance Tips

1. **For large datasets**: Consider using caching
2. **For multiple users**: Deploy on cloud platform
3. **For production**: Add authentication and security

## 🌐 Deployment Options

### Local Development
```bash
streamlit run app.py
```

### Cloud Deployment
- **Streamlit Community Cloud**: Free hosting option
- **Heroku**: Easy deployment with Procfile
- **AWS/Azure/GCP**: Custom cloud deployment
- **Docker**: Containerized deployment

### Docker Deployment
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements_streamlit.txt .
RUN pip install -r requirements_streamlit.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

## 📈 Future Enhancements

### Planned Features
- [ ] User authentication system
- [ ] Patient history tracking
- [ ] Multiple model comparison
- [ ] Export results functionality
- [ ] Mobile app version
- [ ] Integration with health APIs
- [ ] Real-time monitoring dashboard

### Model Improvements
- [ ] Ensemble methods
- [ ] Deep learning models
- [ ] Feature engineering
- [ ] Cross-validation
- [ ] Hyperparameter tuning

## 📞 Support

### Technical Support
- **GitHub Issues**: Report bugs and feature requests
- **Documentation**: Check README and code comments
- **Community**: Join Streamlit community forums

### Medical Support
- **Healthcare Providers**: Consult for medical decisions
- **Emergency Services**: For urgent medical concerns
- **Health Organizations**: WHO, ADA guidelines

## 📄 License

This project is for educational and research purposes. Please refer to the license file for usage terms.

## 🙏 Acknowledgments

- **Pima Indians Diabetes Database**: Original dataset providers
- **Scikit-learn**: Machine learning library
- **Streamlit**: Web application framework
- **Plotly**: Visualization library
- **Medical Community**: For diabetes research and guidelines

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Developer**: AI/ML Team  
**Contact**: Through GitHub issues

🏥 **Stay Healthy, Stay Informed!**
