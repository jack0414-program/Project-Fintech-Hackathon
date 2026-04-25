@echo off
echo ========================================
echo Starting MoneyMate Backend Server
echo ========================================
echo.
cd backend

REM Check if venv exists, if not use system Python
if exist "venv\Scripts\activate.bat" (
    echo Using virtual environment...
    call venv\Scripts\activate
) else (
    echo Using system Python...
)

echo.
echo Starting Flask server on http://localhost:5000
echo Keep this window open while using the app!
echo Press Ctrl+C to stop the server
echo.
python app.py
