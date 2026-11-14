@echo off
echo ========================================================
echo   Launching Netflix EDA Streamlit Dashboard...
echo ========================================================
echo.
if exist "venv\Scripts\python.exe" (
    venv\Scripts\python.exe -m streamlit run app.py
) else (
    python -m streamlit run app.py
)
pause
