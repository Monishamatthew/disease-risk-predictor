# Development Guide - VS Code Setup

## 🎯 Complete VS Code Development Environment

### Quick Start Commands

| Task | VS Code Method | Terminal Command |
|------|----------------|------------------|
| **Run App** | Press `F5` | `python simple_app.py` |
| **Run Launcher** | Press `F5` → Select "VS Code Launcher" | `python run_in_vscode.py` |
| **Run Tests** | `Ctrl+Shift+P` → "Tasks: Run Task" → "🧪 Run All Tests" | `python test_ml_fixes.py` |
| **Install Packages** | `Ctrl+Shift+P` → "Tasks: Run Task" → "📦 Install Requirements" | `pip install -r requirements.txt` |

---

## 🔧 VS Code Configuration Files Created

### 1. **Launch Configurations** (`.vscode/launch.json`)
- 🚀 **Run Diabetes Risk Assessment Tool** - Main Flask app
- 🎯 **VS Code Launcher** - Enhanced launcher with error checking
- 🧪 **Run ML Tests** - Test the ML pipeline
- 🤖 **Test Chatbot** - Test chatbot functionality

### 2. **Tasks** (`.vscode/tasks.json`)
- 🚀 **Start Flask App** - Quick app startup
- 🧪 **Run All Tests** - Execute test suite
- 📦 **Install Requirements** - Install Python packages

### 3. **Settings** (`.vscode/settings.json`)
- Python interpreter configuration
- Linting and formatting setup
- Terminal preferences
- File associations

### 4. **Extensions** (`.vscode/extensions.json`)
- Recommended VS Code extensions for Python development
- Auto-suggests installation when opening project

---

## 🚀 Running Methods

### Method 1: F5 Debug (Recommended)
1. **Press** `F5`
2. **Select** "🚀 Run Diabetes Risk Assessment Tool"
3. **Browser opens automatically** at http://localhost:5000

### Method 2: Enhanced Launcher
1. **Press** `F5`
2. **Select** "🎯 VS Code Launcher"
3. **Automatic requirement checking and installation**
4. **Browser opens automatically**

### Method 3: Terminal
1. **Open Terminal**: `Ctrl + `` (backtick)
2. **Run**: `python simple_app.py`
3. **Open browser**: http://localhost:5000

### Method 4: Tasks
1. **Press**: `Ctrl+Shift+P`
2. **Type**: "Tasks: Run Task"
3. **Select**: "🚀 Start Flask App"

---

## 🛠️ Development Workflow

### 1. **Initial Setup**
```bash
# Install requirements
pip install -r requirements.txt

# Or use VS Code task
Ctrl+Shift+P → "Tasks: Run Task" → "📦 Install Requirements"
```

### 2. **Daily Development**
1. **Open VS Code** in project folder
2. **Press F5** to run with debugging
3. **Make changes** to code
4. **Flask auto-reloads** on file changes
5. **Refresh browser** to see updates

### 3. **Testing**
```bash
# Test ML pipeline
python test_ml_fixes.py

# Test chatbot
python test_friendly_chatbot.py

# Or use VS Code launch configs (F5)
```

### 4. **Debugging**
- **Set breakpoints** by clicking line numbers
- **Press F5** to start debugging
- **Use debug console** for variable inspection
- **Step through code** with F10/F11

---

## 📁 Project Structure

```
disease-risk-predictor/
├── .vscode/                    # VS Code configuration
│   ├── launch.json            # Debug configurations
│   ├── tasks.json             # Task definitions
│   ├── settings.json          # Workspace settings
│   └── extensions.json        # Recommended extensions
├── simple_app.py              # Main Flask application
├── run_in_vscode.py           # Enhanced VS Code launcher
├── model.pkl                  # Trained ML model
├── scaler.pkl                 # Feature scaler
├── data/
│   └── diabetes.csv           # Training dataset
├── test_*.py                  # Test files
├── requirements.txt           # Python dependencies
└── *.md                       # Documentation files
```

---

## 🎯 VS Code Features Configured

### **IntelliSense & Code Completion**
- ✅ Python language server (Pylance)
- ✅ Auto-completion for Flask, pandas, sklearn
- ✅ Type hints and error detection

### **Debugging**
- ✅ Breakpoint support
- ✅ Variable inspection
- ✅ Call stack navigation
- ✅ Debug console

### **Terminal Integration**
- ✅ Integrated terminal
- ✅ Multiple terminal support
- ✅ PowerShell/Command Prompt support

### **Git Integration**
- ✅ Source control panel
- ✅ GitLens extension recommended
- ✅ Diff viewing and staging

---

## 🚨 Troubleshooting

### Issue: "Python not found"
**Solution**:
1. Install Python from python.org
2. Add to PATH during installation
3. Restart VS Code
4. Select Python interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter"

### Issue: "Module not found"
**Solution**:
```bash
pip install -r requirements.txt
```
Or use VS Code task: `Ctrl+Shift+P` → "Tasks: Run Task" → "📦 Install Requirements"

### Issue: "Port already in use"
**Solution**:
1. Stop running process: `Ctrl+C` in terminal
2. Or kill process: `Ctrl+Shift+P` → "Python: Stop All Python Processes"

### Issue: Flask not auto-reloading
**Solution**:
- Ensure `debug=True` in `app.run()`
- Save files with `Ctrl+S`
- Check terminal for error messages

---

## 🎉 Success Indicators

### When running successfully:
```
🚀 DISEASE RISK PREDICTION SYSTEM
==================================================
✅ Model and scaler loaded
🌐 Starting Flask server...
📱 Open browser: http://localhost:5000
```

### Browser should show:
- ✅ Professional medical interface
- ✅ Input form with helpful placeholders
- ✅ Health assistant chatbot
- ✅ Risk prediction functionality

---

## 📊 Testing Your Setup

### 1. **Quick Test**
- Run app with `F5`
- Enter sample data:
  ```
  Pregnancies: 2
  Glucose: 150
  Blood Pressure: 125
  BMI: 28
  Age: 45
  ```
- Click "Predict Risk"
- Chat with assistant: "Hi, what should I do?"

### 2. **ML Pipeline Test**
- Press `F5` → Select "🧪 Run ML Tests"
- Should show: "✅ PASS: All tests passing"

### 3. **Chatbot Test**
- Press `F5` → Select "🤖 Test Chatbot"
- Should show friendly responses with emojis

---

## 🎯 Next Steps

1. **Customize VS Code** with your preferred themes and extensions
2. **Set up virtual environment** for isolated development
3. **Configure Git** for version control
4. **Add more tests** for comprehensive coverage
5. **Deploy to production** when ready

Your VS Code environment is now fully configured for professional development of the Diabetes Risk Assessment Tool! 🚀