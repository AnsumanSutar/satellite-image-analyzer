@echo off
echo Setting up Virtual Environment for Satellite Image Analyzer...
python -m venv venv
call venv\Scripts\activate.bat
echo Upgrading pip...
python -m pip install --upgrade pip
echo Installing requirements...
pip install -r requirements.txt
echo Setup Complete! Run 'venv\Scripts\activate' to activate it, then 'streamlit run app.py' to start the app.
pause
