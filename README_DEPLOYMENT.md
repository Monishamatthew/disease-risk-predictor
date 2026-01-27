# 🏥 Diabetes Risk Assessment Tool - Deployment Ready

## 📁 New Project Structure

```
disease-risk-predictor/
├── 🔧 backend_new/              # Backend API (Flask)
│   ├── app.py                   # Main Flask application
│   ├── model.pkl                # Trained ML model
│   ├── scaler.pkl               # Feature scaler
│   ├── requirements.txt         # Python dependencies
│   └── vercel.json              # Vercel configuration
├── 🎨 frontend_new/             # Frontend (HTML/CSS/JS)
│   ├── index.html               # Main HTML file
│   ├── js/app.js                # JavaScript application
│   └── vercel.json              # Vercel configuration
├── 📖 DEPLOYMENT_GUIDE.md       # Deployment instructions
└── 📋 README_DEPLOYMENT.md      # This file
```

---

## 🚀 Quick Deployment

### 1. **Deploy Backend to Vercel**
```bash
cd backend_new
vercel --prod
# Note the URL: https://your-backend-url.vercel.app
```

### 2. **Update Frontend API URL**
Edit `frontend_new/js/app.js`:
```javascript
const API_BASE_URL = 'https://your-backend-url.vercel.app/api';
```

### 3. **Deploy Frontend to Vercel**
```bash
cd frontend_new
vercel --prod
# Access at: https://your-frontend-url.vercel.app
```

---

## 🎯 Features

### 🔬 **Backend API**
- **ML Prediction**: Random Forest model with 75%+ accuracy
- **Health Chatbot**: Natural language processing
- **30-Day Plans**: Personalized health recommendations
- **CORS Enabled**: Cross-origin requests supported
- **Error Handling**: Comprehensive error responses

### 🎨 **Frontend Interface**
- **Professional Design**: Medical-grade interface
- **Responsive Layout**: Works on all devices
- **Real-time Chat**: Interactive health assistant
- **Input Validation**: Helpful placeholders and validation
- **Loading States**: User-friendly loading indicators

---

## 🧪 API Endpoints

### **Health Check**
```
GET /
Response: {"status": "healthy", "model_loaded": true}
```

### **Risk Prediction**
```
POST /api/predict
Body: {
  "pregnancies": 2,
  "glucose": 150,
  "bloodPressure": 125,
  "skinThickness": 25,
  "insulin": 150,
  "bmi": 28,
  "diabetesPedigreeFunction": 0.6,
  "age": 45
}
Response: {
  "risk_percentage": 65.5,
  "risk_level": "High Risk",
  "main_reasons": ["High glucose level", "High blood pressure"]
}
```

### **Chatbot**
```
POST /api/chat
Body: {
  "user_question": "Why is my risk high?",
  "latest_prediction": {...}
}
Response: {
  "reply": "Your risk is high mainly due to elevated glucose..."
}
```

### **Health Plan**
```
POST /api/health-plan
Body: {
  "risk_level": "High Risk",
  "input_values": {...}
}
Response: {
  "week1": "🚨 IMMEDIATE RISK REDUCTION...",
  "week2": "🥗 STRICT DIETARY INTERVENTION...",
  "week3": "💪 SUPERVISED ACTIVITY...",
  "week4": "📊 MEDICAL FOLLOW-UP..."
}
```

---

## 🔧 Local Development

### Backend
```bash
cd backend_new
pip install -r requirements.txt
python app.py
# Runs on http://localhost:5000
```

### Frontend
```bash
cd frontend_new
# Update API_BASE_URL to http://localhost:5000/api
# Open index.html in browser or use live server
```

---

## 🛡️ Security Features

- ✅ **Input Validation**: All inputs validated on backend
- ✅ **Error Handling**: No sensitive data exposed in errors
- ✅ **CORS Configuration**: Controlled cross-origin access
- ✅ **Medical Disclaimers**: Proper educational disclaimers
- ✅ **No Sensitive Data**: No API keys or secrets in frontend

---

## 📊 Technology Stack

### **Backend**
- **Framework**: Flask 2.3.3
- **ML Library**: Scikit-learn 1.3.0
- **Data Processing**: Pandas 2.0.3, NumPy 1.24.3
- **Deployment**: Vercel Serverless Functions

### **Frontend**
- **Languages**: HTML5, CSS3, JavaScript (ES6+)
- **Styling**: Custom CSS with responsive design
- **API Communication**: Fetch API
- **Deployment**: Vercel Static Hosting

---

## 🎨 Design Features

- **Solid Color Theme**: Professional red (#dc2626) throughout
- **No Gradients**: Clean, solid color design
- **Responsive Grid**: Works on desktop, tablet, mobile
- **Loading States**: Visual feedback for all operations
- **Error Handling**: User-friendly error messages
- **Accessibility**: Proper labels and semantic HTML

---

## 📱 Mobile Responsive

- ✅ **Responsive Grid**: Adapts to screen size
- ✅ **Touch-Friendly**: Large buttons and inputs
- ✅ **Readable Text**: Appropriate font sizes
- ✅ **Optimized Layout**: Single column on mobile

---

## 🧪 Testing

### **Sample Test Data**
```json
{
  "pregnancies": 2,
  "glucose": 150,
  "bloodPressure": 125,
  "skinThickness": 25,
  "insulin": 150,
  "bmi": 28,
  "diabetesPedigreeFunction": 0.6,
  "age": 45
}
```

### **Expected Results**
- **Risk Level**: Medium Risk or High Risk
- **Chatbot**: Friendly, contextual responses
- **Health Plan**: Personalized 4-week plan

---

## 🚨 Important Notes

### **Before Deployment**
1. **Update API URL** in frontend JavaScript
2. **Test all endpoints** with sample data
3. **Verify CORS** configuration
4. **Check model files** are included in backend

### **After Deployment**
1. **Test complete workflow** on production
2. **Verify chatbot responses** are working
3. **Check health plan generation**
4. **Test on multiple devices**

---

## 🎯 Production URLs

After deployment:
- **Backend**: `https://diabetes-risk-backend.vercel.app`
- **Frontend**: `https://diabetes-risk-frontend.vercel.app`

---

## 📞 Support

If you encounter issues:
1. Check the **DEPLOYMENT_GUIDE.md** for detailed instructions
2. Verify **API_BASE_URL** is correctly set
3. Check browser console for JavaScript errors
4. Test backend endpoints directly

**Your professional Diabetes Risk Assessment Tool is ready for deployment!** 🚀