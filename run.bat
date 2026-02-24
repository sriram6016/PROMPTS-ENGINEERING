@echo off
echo Starting Prompt Engineering Challenge...
echo.

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Starting Flask Backend on port 5000...
start cmd /k "venv\Scripts\activate.bat && python backend/app.py"

timeout /t 3 /nobreak >nul

echo.
echo Starting Streamlit Frontend on port 8501...
start cmd /k "venv\Scripts\activate.bat && streamlit run streamlit.py"

echo.
echo Both services are starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:8501
echo.
pause
