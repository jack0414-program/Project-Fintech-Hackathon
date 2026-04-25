@echo off
echo ========================================
echo Testing Backend Connection
echo ========================================
echo.

echo Checking if backend is running...
echo.

curl -s http://localhost:5000/api/health >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Backend is NOT running!
    echo.
    echo Please start the backend first:
    echo 1. Double-click "run-backend.bat"
    echo 2. Wait for "Running on http://127.0.0.1:5000"
    echo 3. Then try this test again
) else (
    echo ✅ Backend is running!
    echo.
    echo Response from backend:
    curl -s http://localhost:5000/api/health
    echo.
    echo.
    echo ✅ Everything looks good!
    echo You can now open http://localhost:8000 in your browser
)

echo.
echo ========================================
pause
