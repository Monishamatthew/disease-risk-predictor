#!/usr/bin/env python3
"""
Disease Risk Prediction System - Easy Startup Script
====================================================
Automatically starts both backend and frontend servers
"""

import subprocess
import sys
import time
import os
import webbrowser
from threading import Thread

def start_backend():
    """Start Flask backend server"""
    print("🔧 Starting Flask Backend...")
    try:
        os.chdir("backend")
        subprocess.run([sys.executable, "app.py"], check=True)
    except Exception as e:
        print(f"❌ Backend startup failed: {e}")

def start_frontend():
    """Start React frontend server"""
    print("🎨 Starting React Frontend...")
    try:
        os.chdir("..")  # Go back to root directory
        subprocess.run(["npm", "run", "dev"], check=True)
    except Exception as e:
        print(f"❌ Frontend startup failed: {e}")

def check_dependencies():
    """Check if all dependencies are installed"""
    print("🔍 Checking Dependencies...")
    
    # Check Python packages
    try:
        import flask, sklearn, pandas, joblib
        print("✅ Python packages: OK")
    except ImportError as e:
        print(f"❌ Missing Python package: {e}")
        print("💡 Run: pip install -r backend/requirements.txt")
        return False
    
    # Check if npm is available
    try:
        subprocess.run(["npm", "--version"], capture_output=True, check=True)
        print("✅ Node.js/npm: OK")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ npm not found. Please install Node.js")
        return False
    
    # Check if model files exist
    if os.path.exists("backend/model.pkl") and os.path.exists("backend/scaler.pkl"):
        print("✅ ML Models: OK")
    else:
        print("❌ ML model files missing")
        print("💡 Run: cd backend && python model_training.py")
        return False
    
    return True

def main():
    """Main startup function"""
    print("🚀 DISEASE RISK PREDICTION SYSTEM")
    print("=" * 50)
    print("🎯 Starting complete ML-powered health assessment system")
    print("📊 Features: Real ML predictions, Rule-based chatbot, Health plans")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Dependency check failed. Please install missing components.")
        return
    
    print("\n✅ All dependencies satisfied!")
    print("\n🔄 Starting servers...")
    
    # Start backend in a separate thread
    backend_thread = Thread(target=start_backend, daemon=True)
    backend_thread.start()
    
    # Wait for backend to start
    print("⏳ Waiting for backend to initialize...")
    time.sleep(5)
    
    # Start frontend in a separate thread
    frontend_thread = Thread(target=start_frontend, daemon=True)
    frontend_thread.start()
    
    # Wait for frontend to start
    print("⏳ Waiting for frontend to initialize...")
    time.sleep(8)
    
    # Open browser
    print("\n🌐 Opening browser...")
    try:
        webbrowser.open("http://localhost:5175")
    except:
        print("Could not open browser automatically")
    
    print("\n" + "=" * 50)
    print("🎉 SYSTEM READY!")
    print("=" * 50)
    print("🔧 Backend API: http://127.0.0.1:5000")
    print("🎨 Frontend UI: http://localhost:5175")
    print("📊 Health Check: http://127.0.0.1:5000/health")
    print("=" * 50)
    print("💡 Press Ctrl+C to stop both servers")
    print("📋 Complete health assessment form to get ML predictions")
    print("💬 Use chatbot for health questions and explanations")
    print("📅 Generate personalized 30-day health improvement plans")
    
    try:
        # Keep the main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Shutting down servers...")
        print("👋 Thank you for using Disease Risk Prediction System!")

if __name__ == "__main__":
    main()