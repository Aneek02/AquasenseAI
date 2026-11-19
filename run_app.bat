@echo off
title AquaSense AI - Web Application
echo ========================================================
echo  AquaSense AI - Smart Water Resource Management
echo ========================================================
cd /d "%~dp0"
call venv\Scripts\activate.bat
echo Launching Streamlit web server...
streamlit run app.py
pause
