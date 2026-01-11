
@echo off
echo ===============================
echo Starting Streamlit Music Generator
echo ===============================

python --version
IF %ERRORLEVEL% NEQ 0 (
    echo ❌ Python not found. Install Python 3.10+
    pause
    exit
)

pip install -r requirements.txt

streamlit run app.py

pause
