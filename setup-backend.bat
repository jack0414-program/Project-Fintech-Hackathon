@echo off
echo ========================================
echo MoneyMate Backend Setup
echo ========================================
echo.

cd backend

echo Creating virtual environment...
python -m venv venv

echo.
echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Creating .env file...
if not exist .env (
    copy .env.example .env
    echo .env file created. Please edit it with your API keys.
) else (
    echo .env file already exists.
)

echo.
echo ========================================
echo Backend setup complete!
echo ========================================
echo.
echo To run the backend:
echo   1. cd backend
echo   2. venv\Scripts\activate
echo   3. python app.py
echo.
pause
