@echo off
REM AI Vehicle Comparator Setup Script for Windows
REM This script sets up the project environment

echo 🚀 Setting up AI Vehicle Comparator...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📚 Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    echo 🔑 Creating .env file...
    copy .env.example .env
    echo ⚠️  Please edit .env file and add your OpenAI API key
)

echo ✅ Setup complete!
echo.
echo 🎯 Next steps:
echo 1. Edit .env file and add your OpenAI API key
echo 2. Run: streamlit run app.py
echo.
echo 🌐 The app will be available at: http://localhost:8501
pause