@echo off
echo ========================================
echo Starting MoneyMate Application
echo ========================================
echo.

echo Starting Backend Server...
start "MoneyMate Backend" cmd /k "cd backend && venv\Scripts\activate && python app.py"

timeout /t 3 /nobreak >nul

echo Starting Frontend Server...
start "MoneyMate Frontend" cmd /k "cd frontend && npm start"

echo.
echo ========================================
echo Both servers are starting!
echo ========================================
echo.
echo Backend: http://localhost:5000
echo Frontend: Follow Expo instructions in the new window
echo.
echo Press any key to exit this window...
pause >nul
