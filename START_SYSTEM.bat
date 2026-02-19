@echo off
echo ========================================
echo Academic Intelligence System
echo ========================================
echo.
echo Starting Backend Server...
start "Backend Server" cmd /k "cd backend && venv\Scripts\python app.py"
echo.
echo Waiting 3 seconds for server to start...
timeout /t 3 /nobreak >nul
echo.
echo Opening Dashboard...
start index.html
echo.
echo ========================================
echo System is now running!
echo ========================================
echo.
echo Backend: http://localhost:5000
echo Dashboard: Opened in your browser
echo.
echo Login with:
echo   Username: admin
echo   Password: admin123
echo.
echo Press any key to exit this window...
echo (Backend will keep running)
pause >nul
