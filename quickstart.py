#!/usr/bin/env python3
"""
Quick start script for local testing
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.8+"""
    if sys.version_info < (3, 8):
        print(f"❌ Python 3.8+ required, you have {sys.version_info.major}.{sys.version_info.minor}")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} OK")

def install_requirements():
    """Install requirements"""
    print("\n📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        sys.exit(1)

def run_streamlit():
    """Run Streamlit app"""
    print("\n🚀 Starting Streamlit app...")
    print("   App will open at: http://localhost:8501")
    print("   Press Ctrl+C to stop\n")
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n\n👋 App stopped")
    except Exception as e:
        print(f"❌ Error running app: {e}")
        sys.exit(1)

def main():
    print("=" * 60)
    print("🇱🇰 Sinhala Spelling Correction Demo - Quick Start")
    print("=" * 60)
    
    # Check Python version
    check_python_version()
    
    # Check if files exist
    print("\n📁 Checking files...")
    required_files = ['app.py', 'inference.py', 'evaluation.py', 'models.txt',
                     'prediction_youtube-sinhala-asr - prediction_youtube-sinhala-asr.csv']
    
    for file in required_files:
        if not Path(file).exists():
            print(f"❌ Missing required file: {file}")
            sys.exit(1)
    print("✅ All required files present")
    
    # Install requirements
    install_requirements()
    
    # Run app
    run_streamlit()

if __name__ == '__main__':
    main()
