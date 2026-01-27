#!/usr/bin/env python3
"""
VS Code Launcher for Diabetes Risk Assessment Tool
==================================================
This script provides an easy way to run the application from VS Code
with proper error handling and user guidance.
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def check_requirements():
    """Check if all required packages are installed"""
    required_packages = [
        'flask', 'flask_cors', 'pandas', 'numpy', 
        'scikit-learn', 'joblib'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    return missing_packages

def install_requirements():
    """Install missing requirements"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install packages. Please run manually:")
        print("   pip install -r requirements.txt")
        return False

def check_files():
    """Check if required files exist"""
    required_files = [
        'simple_app.py',
        'model.pkl',
        'scaler.pkl',
        'data/diabetes.csv'
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    return missing_files

def main():
    """Main function to run the application"""
    print("🚀 VS Code Launcher for Diabetes Risk Assessment Tool")
    print("=" * 60)
    
    # Check if required files exist
    missing_files = check_files()
    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        print("\nPlease ensure all files are in the correct location.")
        return False
    
    # Check requirements
    missing_packages = check_requirements()
    if missing_packages:
        print("⚠️  Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        
        response = input("\nWould you like to install them now? (y/n): ")
        if response.lower() == 'y':
            if not install_requirements():
                return False
        else:
            print("Please install the required packages and try again.")
            return False
    
    print("✅ All requirements satisfied!")
    print("\n🌐 Starting Flask application...")
    
    # Import and run the main application
    try:
        # Add current directory to Python path
        sys.path.insert(0, os.getcwd())
        
        # Import the main app
        from simple_app import app
        
        print("📱 Application will open in your browser automatically")
        print("🔧 Available at: http://localhost:5000")
        print("🛑 Press Ctrl+C to stop the server")
        print("=" * 60)
        
        # Open browser after a short delay
        def open_browser():
            time.sleep(2)
            webbrowser.open('http://localhost:5000')
        
        import threading
        browser_thread = threading.Thread(target=open_browser)
        browser_thread.daemon = True
        browser_thread.start()
        
        # Run the Flask app
        app.run(host='0.0.0.0', port=5000, debug=True)
        
    except ImportError as e:
        print(f"❌ Error importing application: {e}")
        print("Please check that simple_app.py exists and is valid.")
        return False
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        return False
    
    return True

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Application stopped by user")
        print("Thank you for using the Diabetes Risk Assessment Tool!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please check the error message above and try again.")