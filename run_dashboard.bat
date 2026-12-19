@echo off
title Flight Deck 2015 - Apache Spark Dashboard
cd /d "%~dp0"
python -c "import streamlit, plotly, pandas" 2>nul
if errorlevel 1 (
    echo Installing required packages ^(streamlit, plotly, pandas^)...
    python -m pip install -r requirements.txt
)
echo Starting Flight Deck 2015 Dashboard...
python -m streamlit run app.py
pause
