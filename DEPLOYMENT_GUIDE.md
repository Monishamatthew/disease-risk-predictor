# Deployment Guide - Vercel Setup

## 🚀 Project Structure for Deployment

```
disease-risk-predictor/
├── backend_new/           # Backend API (Flask)
│   ├── app.py            # Main Flask application
│   ├── model.pkl         # Trained ML model
│   ├── scaler.pkl        # Feature scaler
│   ├── requirements.txt  # Python dependencies
│   └── vercel.json       # Vercel backend config
├── frontend_new/         # Frontend (HTML/CSS/JS)
│   ├── index.html        # Main HTML file
│   ├── js/app.js         # JavaScript application
│   └── vercel.json       # Vercel frontend config
└── DEPLOYMENT_GUIDE.md   # This file
```

---

## 🔧 Backend Deployment (Vercel)

### Step 1: Deploy Backend
1. **Create new Vercel project** for backend:
   ```bash
   cd backend_new
   vercel --prod
   ```

2. **Configure environment**:
   - Project name: `diabetes-risk-backend`
   - Framework: `Other`
   - Build command: (leave empty)
   - Output directory: (leave empty)

3. **Note the backend URL**: 
   - Example: `https://diabetes-risk-backend.vercel.app`

### Step 2: Backend Features
- ✅ **API Endpoints**:
  - `GET /` - Health check
  - `POST /api/predict` - Risk prediction
  - `POST /api/chat` - Chatbot responses
  - `POST /api/health-plan` - 30-day plans

- ✅ **ML Model**: Trained Random Forest with scaler
- ✅ **CORS**: Configured for cross-origin requests
- ✅ **Error Handling**: Comprehensive error responses

---

## 🎨 Frontend Deployment (Vercel)

### Step 1: Update API URL
1. **Edit** `frontend_new/js/app.js`
2. **Replace** `API_BASE_URL` with your backend URL:
   ```javascript
   const API_BASE_URL = 'https://your-backend-url.vercel.app/api';
   ```

### Step 2: Deploy Frontend
1. **Create new Vercel project** for frontend:
   ```bash
   cd frontend_new
   vercel --prod
   ```

2. **Configure environment**:
   - Project name: `diabetes-risk-frontend`
   - Framework: `Other`
   - Build command: (leave empty)
   - Output directory: (leave empty)

3. **Access your app**:
   - Example: `https://diabetes-risk-frontend.vercel.app`

---

## 🔗 Complete Deployment Steps

### 1. **Backend First**
```bash
# Navigate to backend
cd backend_new

# Deploy to Vercel
vercel --prod

# Note the URL (e.g., https://diabetes-risk-backend.vercel.app)
```

### 2. **Update Frontend**
```bash
# Edit frontend_new/js/app.js
# Replace API_BASE_URL with your backend URL
const API_BASE_URL = 'https://diabetes-risk-backend.vercel.app/api';
```

### 3. **Frontend Deployment**
```bash
# Navigate to frontend
cd frontend_new

# Deploy to Vercel
vercel --prod

# Access your app at the provided URL
```

---

## 🧪 Testing Deployment

### Backend Testing
```bash
# Test health check
curl https://your-backend-url.vercel.app/

# Test prediction
curl -X POST https://your-backend-url.vercel.app/api/predict \
  -H "Content-Type: application/json" \
  -d '{"glucose": 150, "bloodPressure": 125, "bmi": 28, "age": 45}'
```

### Frontend Testing
1. **Open** your frontend URL
2. **Fill form** with sample data
3. **Click** "Predict Risk"
4. **Test chatbot** with questions
5. **Verify** health plan generation

---

## 🛠️ Troubleshooting

### Backend Issues
- **Model not loading**: Ensure `model.pkl` and `scaler.pkl` are in backend folder
- **CORS errors**: Check CORS configuration in `app.py`
- **Import errors**: Verify `requirements.txt` has all dependencies

### Frontend Issues
- **API not connecting**: Check `API_BASE_URL` in `app.js`
- **CORS blocked**: Ensure backend allows frontend domain
- **Loading errors**: Check browser console for JavaScript errors

### Common Solutions
```bash
# Redeploy backend
cd backend_new && vercel --prod

# Redeploy frontend
cd frontend_new && vercel --prod

# Check logs
vercel logs [deployment-url]
```

---

## 📊 Environment Variables (Optional)

### Backend (.env)
```
FLASK_ENV=production
MODEL_PATH=./model.pkl
SCALER_PATH=./scaler.pkl
```

### Frontend (Environment-specific)
```javascript
const API_BASE_URL = process.env.NODE_ENV === 'production' 
  ? 'https://your-backend-url.vercel.app/api'
  : 'http://localhost:5000/api';
```

---

## 🎯 Production Checklist

### Backend ✅
- [ ] Model files included (`model.pkl`, `scaler.pkl`)
- [ ] Dependencies in `requirements.txt`
- [ ] CORS configured for frontend domain
- [ ] Error handling implemented
- [ ] Health check endpoint working

### Frontend ✅
- [ ] API URL updated to production backend
- [ ] All features tested (prediction, chat, health plan)
- [ ] Responsive design working
- [ ] Error handling for API failures
- [ ] Loading states implemented

### Security ✅
- [ ] No sensitive data in frontend
- [ ] API rate limiting (if needed)
- [ ] Input validation on backend
- [ ] Medical disclaimers present

---

## 🚀 Final URLs

After deployment, you'll have:
- **Backend API**: `https://diabetes-risk-backend.vercel.app`
- **Frontend App**: `https://diabetes-risk-frontend.vercel.app`

**Your Diabetes Risk Assessment Tool is ready for production!** 🏥💻

---

## 📱 Alternative Deployment Options

### Netlify (Frontend)
```bash
# Install Netlify CLI
npm install -g netlify-cli

# Deploy frontend
cd frontend_new
netlify deploy --prod --dir .
```

### Railway (Backend)
```bash
# Install Railway CLI
npm install -g @railway/cli

# Deploy backend
cd backend_new
railway login
railway deploy
```

### Heroku (Backend)
```bash
# Create Procfile
echo "web: python app.py" > Procfile

# Deploy to Heroku
heroku create diabetes-risk-backend
git push heroku main
```

Choose the deployment platform that best fits your needs!