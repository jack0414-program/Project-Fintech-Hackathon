@echo off
echo ========================================
echo Seeding MoneyMate Database
echo ========================================
echo.

cd backend
venv\Scripts\python.exe seed_data.py

echo.
echo Press any key to exit...
pause >nul
