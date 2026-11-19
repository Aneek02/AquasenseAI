@echo off
title AquaSense AI - Model Training
echo ========================================================
echo  AquaSense AI - Training All Machine Learning Models
echo ========================================================
cd /d "%~dp0"
call venv\Scripts\activate.bat
python train_all_models.py
echo.
echo Model training complete!
pause
