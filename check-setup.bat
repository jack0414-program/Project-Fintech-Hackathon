@echo off
echo ========================================
echo MoneyMate Setup Checker
echo ========================================
echo.

echo [1/4] Checking Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found! Please install Python from https://www.python.org/downloads/
    echo    Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
) else (
    python --version
    echo ✅ Python is installed
)
echo.

echo [2/4] Checking if backend packages are installed...
cd backend
python -c "import flask" >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Flask not installed. Installing packages...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo ❌ Failed to install packages
        pause
        exit /b 1
    )
) else (
    echo ✅ Backend packages are installed
)
cd ..
echo.

echo [3/4] Checking if database exists...
if exist "backend\moneymate.db" (
    echo ✅ Database exists
) else (
    echo ⚠️  Database not found (will be created on first run)
)
echo.

echo [4/4] Checking if .env file exists...
if exist "backend\.env" (
    echo ✅ .env file exists
) else (
    echo ⚠️  .env file not found. Creating from example...
    copy "backend\.env.example" "backend\.env" >nul
    echo ✅ Created .env file
)
echo.

echo ========================================
echo Setup Check Complete!
echo ========================================
echo.
echo To start the app:
echo 1. Double-click "run-backend.bat"
echo 2. Double-click "run-web-frontend.bat"
echo 3. Open browser to http://localhost:8000
echo.
pause
