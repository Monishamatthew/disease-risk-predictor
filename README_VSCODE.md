# 🚀 Diabetes Risk Assessment Tool - VS Code Edition

## Quick Start in VS Code

### 1. **Open Project**
- Open VS Code
- File → Open Folder → Select `disease-risk-predictor`

### 2. **Install Extensions** (Auto-prompted)
VS Code will suggest installing recommended extensions. Click "Install All" for the best experience.

### 3. **Run the Application**
**Method 1 (Easiest)**: Press `F5` → Select "🚀 Run Diabetes Risk Assessment Tool"

**Method 2 (Enhanced)**: Press `F5` → Select "🎯 VS Code Launcher (Enhanced)"

**Method 3 (Terminal)**: `Ctrl + `` → Type `python simple_app.py`

### 4. **Access the Tool**
Browser opens automatically at: **http://localhost:5000**

---

## 🎯 VS Code Features Configured

### **Debug Configurations** (Press F5)
- 🚀 **Main App** - Run the diabetes risk assessment tool
- 🎯 **Enhanced Launcher** - With automatic setup and error checking
- 🧪 **ML Tests** - Test the machine learning pipeline
- 🤖 **Chatbot Tests** - Test the health assistant

### **Tasks** (Ctrl+Shift+P → "Tasks: Run Task")
- 🚀 **Start Flask App** - Quick application startup
- 🧪 **Run All Tests** - Execute the complete test suite
- 📦 **Install Requirements** - Install Python dependencies

### **Recommended Extensions**
- **Python** - Essential Python support
- **Pylance** - Advanced Python language features
- **GitLens** - Enhanced Git capabilities
- **Black Formatter** - Code formatting
- **Flake8** - Code linting

---

## 🏥 Application Features

### **🔬 ML Risk Prediction**
- Trained Random Forest model with 75%+ accuracy
- Proper probability thresholds for risk classification
- Real-time diabetes risk assessment

### **🤖 Intelligent Health Assistant**
- Natural language processing
- Context-aware responses
- Friendly, supportive tone with emojis
- Answers questions like:
  - "Hi, what should I do?"
  - "Why is my risk high?"
  - "Tell me about my glucose levels"

### **📅 Personalized Health Plans**
- 30-day improvement plans
- Risk-level specific recommendations
- Weekly structured goals

### **📊 Professional Interface**
- Medical-grade design
- Helpful input placeholders
- Clear risk explanations
- Safety disclaimers

---

## 🧪 Testing in VS Code

### **Run Tests**
1. Press `F5`
2. Select test configuration:
   - 🧪 **ML Tests** - Validate machine learning pipeline
   - 🤖 **Chatbot Tests** - Test natural language responses

### **Sample Test Data**
```
Pregnancies: 2
Glucose: 150 (mg/dL)
Blood Pressure: 125 (mmHg)
Skin Thickness: 25 (mm)
Insulin: 150 (µU/mL)
BMI: 28.0
Diabetes Pedigree Function: 0.6
Age: 45
```

### **Expected Results**
- **Risk Level**: Medium Risk or High Risk
- **Chatbot Response**: Friendly, context-aware advice
- **Health Plan**: Personalized 30-day improvement plan

---

## 🛠️ Development Workflow

### **1. Daily Development**
```bash
# Start development
F5 → Select configuration → Start coding

# Make changes
Edit files → Save (Ctrl+S) → Flask auto-reloads

# Test changes
Refresh browser → Test functionality
```

### **2. Debugging**
```bash
# Set breakpoints
Click line numbers → Red dots appear

# Debug mode
F5 → Step through code (F10/F11)

# Inspect variables
Hover over variables → See values
```

### **3. Testing**
```bash
# Quick test
F5 → "🧪 Run ML Tests"

# Comprehensive test
F5 → "🤖 Test Chatbot"
```

---

## 📁 Project Structure

```
disease-risk-predictor/
├── .vscode/                   # VS Code configuration
│   ├── launch.json           # Debug configurations
│   ├── tasks.json            # Task definitions
│   ├── settings.json         # Workspace settings
│   └── extensions.json       # Recommended extensions
├── simple_app.py             # 🚀 Main Flask application
├── run_in_vscode.py          # 🎯 Enhanced VS Code launcher
├── model.pkl                 # 🤖 Trained ML model
├── scaler.pkl                # 📊 Feature scaler
├── data/diabetes.csv         # 📈 Training dataset
├── test_*.py                 # 🧪 Test files
├── requirements.txt          # 📦 Dependencies
└── README_VSCODE.md          # 📖 This file
```

---

## 🚨 Troubleshooting

### **Python Not Found**
1. Install Python 3.8+ from python.org
2. Add to PATH during installation
3. Restart VS Code
4. `Ctrl+Shift+P` → "Python: Select Interpreter"

### **Missing Packages**
```bash
# Terminal method
pip install -r requirements.txt

# VS Code method
Ctrl+Shift+P → "Tasks: Run Task" → "📦 Install Requirements"
```

### **Port Already in Use**
```bash
# Stop current process
Ctrl+C in terminal

# Or kill all Python processes
Ctrl+Shift+P → "Python: Stop All Python Processes"
```

### **Flask Not Auto-Reloading**
- Ensure files are saved (`Ctrl+S`)
- Check terminal for error messages
- Restart with `F5`

---

## 🎉 Success Indicators

### **Terminal Output**
```
🚀 DISEASE RISK PREDICTION SYSTEM
==================================================
✅ Model and scaler loaded
🌐 Starting Flask server...
📱 Open browser: http://localhost:5000
```

### **Browser Interface**
- ✅ Professional medical design
- ✅ Input form with helpful placeholders
- ✅ Health assistant chatbot ready
- ✅ Risk prediction working

### **Test Results**
- ✅ ML Tests: "All tests passing"
- ✅ Chatbot Tests: Friendly responses with emojis
- ✅ Sample predictions: Accurate risk assessments

---

## 🎯 VS Code Shortcuts

| Action | Shortcut |
|--------|----------|
| Run/Debug | `F5` |
| Open Terminal | `Ctrl + `` |
| Command Palette | `Ctrl+Shift+P` |
| Quick File Search | `Ctrl+P` |
| Save File | `Ctrl+S` |
| Stop Process | `Ctrl+C` |
| Toggle Sidebar | `Ctrl+B` |
| Split Editor | `Ctrl+\` |

---

## 🌟 Next Steps

1. **Explore the Code**: Use `Ctrl+Click` to navigate functions
2. **Customize Settings**: Adjust VS Code preferences
3. **Add Features**: Extend the application with new functionality
4. **Deploy**: Prepare for production deployment
5. **Share**: Show off your professional ML application!

---

**Your Diabetes Risk Assessment Tool is ready for professional development in VS Code!** 🏥💻

Press `F5` to get started! 🚀