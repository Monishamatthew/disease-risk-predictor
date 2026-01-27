# How to Run Diabetes Risk Assessment Tool in VS Code

## 🚀 Quick Start Guide

### Step 1: Open Project in VS Code
1. **Open VS Code**
2. **File** → **Open Folder**
3. Navigate to your project folder: `disease-risk-predictor`
4. Click **Select Folder**

### Step 2: Set Up Python Environment
1. **Open Terminal in VS Code**: `Ctrl + `` (backtick) or **Terminal** → **New Terminal**
2. **Check Python version**:
   ```bash
   python --version
   ```
3. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

### Step 3: Run the Application

#### Method 1: Using VS Code Terminal (Recommended)
1. **Open Terminal** in VS Code (`Ctrl + `` )
2. **Run the Flask app**:
   ```bash
   python simple_app.py
   ```
3. **Open browser** and go to: `http://localhost:5000`

#### Method 2: Using VS Code Run Button
1. **Open** `simple_app.py` in VS Code
2. **Click the ▶️ Run button** in the top-right corner
3. **Or press** `F5` to run with debugger
4. **Open browser** and go to: `http://localhost:5000`

#### Method 3: Using VS Code Debug Mode
1. **Open** `simple_app.py`
2. **Press** `F5` or go to **Run** → **Start Debugging**
3. **Select** "Python File" when prompted
4. **Open browser** and go to: `http://localhost:5000`

---

## 🔧 VS Code Configuration (Optional)

### Create Launch Configuration
1. **Create** `.vscode/launch.json` file:
   ```json
   {
       "version": "0.2.0",
       "configurations": [
           {
               "name": "Flask App",
               "type": "python",
               "request": "launch",
               "program": "${workspaceFolder}/simple_app.py",
               "console": "integratedTerminal",
               "env": {
                   "FLASK_ENV": "development"
               }
           }
       ]
   }
   ```

### Create Tasks Configuration
1. **Create** `.vscode/tasks.json` file:
   ```json
   {
       "version": "2.0.0",
       "tasks": [
           {
               "label": "Run Flask App",
               "type": "shell",
               "command": "python",
               "args": ["simple_app.py"],
               "group": {
                   "kind": "build",
                   "isDefault": true
               },
               "presentation": {
                   "echo": true,
                   "reveal": "always",
                   "focus": false,
                   "panel": "new"
               }
           }
       ]
   }
   ```

---

## 📋 Prerequisites Check

### Required Software:
- ✅ **Python 3.8+** installed
- ✅ **VS Code** installed
- ✅ **Python Extension** for VS Code

### Required Python Packages:
```bash
pip install flask flask-cors pandas numpy scikit-learn joblib
```

---

## 🎯 VS Code Features You Can Use

### 1. **Integrated Terminal**
- **Open**: `Ctrl + `` (backtick)
- **Run commands** directly in VS Code
- **Multiple terminals** for different tasks

### 2. **Python Debugging**
- **Set breakpoints** by clicking left margin
- **Press F5** to start debugging
- **Step through code** line by line

### 3. **Extensions (Recommended)**
- **Python** (Microsoft) - Essential for Python development
- **Pylance** - Advanced Python language support
- **Python Docstring Generator** - Auto-generate docstrings
- **GitLens** - Enhanced Git capabilities

### 4. **Code Navigation**
- **Ctrl + Click** on functions to jump to definition
- **Ctrl + Shift + P** for command palette
- **Ctrl + P** for quick file search

---

## 🚨 Troubleshooting

### Issue 1: "Python not found"
**Solution**:
1. **Install Python** from python.org
2. **Add Python to PATH** during installation
3. **Restart VS Code**

### Issue 2: "Module not found"
**Solution**:
```bash
pip install -r requirements.txt
```

### Issue 3: "Port already in use"
**Solution**:
1. **Stop running process**: `Ctrl + C` in terminal
2. **Or change port** in `simple_app.py`:
   ```python
   app.run(host='0.0.0.0', port=5001, debug=True)
   ```

### Issue 4: "Flask not found"
**Solution**:
```bash
pip install flask flask-cors
```

---

## 🎉 Success Indicators

When running successfully, you should see:
```
🚀 DISEASE RISK PREDICTION SYSTEM
==================================================
✅ Model and scaler loaded
🌐 Starting Flask server...
📱 Open browser: http://localhost:5000
```

---

## 📱 Testing the Application

### 1. **Open Browser**
- Go to: `http://localhost:5000`

### 2. **Test Features**
- ✅ **Enter health data** in the form
- ✅ **Click "Predict Risk"**
- ✅ **Chat with the assistant**
- ✅ **View health plans**

### 3. **Sample Test Data**
```
Pregnancies: 2
Glucose: 150
Blood Pressure: 125
Skin Thickness: 25
Insulin: 150
BMI: 28
Diabetes Pedigree Function: 0.6
Age: 45
```

---

## 🔄 Development Workflow

### 1. **Make Changes**
- Edit files in VS Code
- Save changes (`Ctrl + S`)

### 2. **Auto-Reload**
- Flask auto-reloads when files change
- Refresh browser to see updates

### 3. **Debug Issues**
- Check terminal for error messages
- Use VS Code debugger (`F5`)
- Set breakpoints for detailed debugging

---

## 🎯 Quick Commands Summary

| Action | Command |
|--------|---------|
| Open Terminal | `Ctrl + `` |
| Run Python File | `F5` or Click ▶️ |
| Stop Process | `Ctrl + C` |
| Quick File Search | `Ctrl + P` |
| Command Palette | `Ctrl + Shift + P` |
| Save File | `Ctrl + S` |

---

**Your Diabetes Risk Assessment Tool is ready to run in VS Code!** 🚀

Follow these steps and you'll have the application running smoothly in your VS Code environment.