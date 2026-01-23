#!/usr/bin/env python3
"""
Run script for Streamlit Diabetes Prediction App
"""

import subprocess
import sys
import os

def check_requirements():
    """Check if required packages are installed"""
    try:
        import streamlit
        import plotly
        import pandas
        import sklearn
        print("✓ All required packages are installed")
        return True
    except ImportError as e:
        print(f"✗ Missing package: {e}")
        print("Please install requirements with:")
        print("pip install -r requirements_streamlit.txt")
        return False

def check_model_files():
    """Check if model files exist"""
    required_files = ['model.pkl', 'scaler.pkl', 'model_metadata.pkl', 'scaler_metadata.pkl']
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"✗ Missing model files: {missing_files}")
        print("Please run the training scripts first to generate model files")
        return False
    else:
        print("✓ All model files are present")
        return True

def run_streamlit_app():
    """Run the Streamlit app"""
    print("🚀 Starting Streamlit Diabetes Prediction App...")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        return
    
    # Check model files
    if not check_model_files():
        return
    
    print("📱 Launching web application...")
    print("🌐 The app will open in your default browser")
    print("🛑 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        # Run streamlit app
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "8501"])
    except KeyboardInterrupt:
        print("\n👋 Streamlit app stopped by user")
    except Exception as e:
        print(f"❌ Error running Streamlit app: {e}")

if __name__ == "__main__":
    run_streamlit_app()
