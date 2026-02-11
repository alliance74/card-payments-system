@echo off
cls
echo ========================================
echo RFID Card Management System
echo Team Blink01
echo ========================================
echo.

echo [1/3] Starting Backend Server...
start "Backend Server" cmd /k "cd backend && npm start"
timeout /t 3 /nobreak >nul
echo ✓ Backend started on http://localhost:3001
echo.

echo [2/3] Starting ESP8266...
echo Please ensure:
echo   - ESP8266 is connected to COM3
echo   - RFID reader is wired correctly
echo   - No other program is using COM3
echo.
pause

start "ESP8266" cmd /k "python -m mpremote connect COM3 exec \"import main\""
timeout /t 3 /nobreak >nul
echo ✓ ESP8266 starting...
echo.

echo [3/3] Opening Dashboard...
timeout /t 2 /nobreak >nul
start http://localhost:3001
echo.

echo ========================================
echo System is running!
echo ========================================
echo.
echo Dashboard: http://localhost:3001
echo.
echo To test:
echo 1. Hold an RFID card near the reader
echo 2. Card info will appear on dashboard
echo 3. Enter amount and click "Top Up"
echo.
echo Press any key to view system status...
pause >nul

echo.
echo Running diagnostics...
echo.
call tools\diagnose.bat
