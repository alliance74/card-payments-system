@echo off
echo ========================================
echo RFID System Diagnostics
echo ========================================
echo.

echo [1/4] Checking Backend Server...
curl -s http://localhost:3001 >nul 2>&1
if %errorlevel% == 0 (
    echo ✓ Backend server is running on port 3001
) else (
    echo ✗ Backend server is NOT running
    echo   Run: cd backend ^&^& node server.js
)
echo.

echo [2/4] Checking ESP8266 Connection...
python -m mpremote connect COM3 ls >nul 2>&1
if %errorlevel% == 0 (
    echo ✓ ESP8266 is connected on COM3
) else (
    echo ✗ Cannot connect to ESP8266 on COM3
    echo   - Close any program using COM3
    echo   - Check USB cable
    echo   - Try unplugging and replugging
)
echo.

echo [3/4] Checking Files on ESP8266...
python -m mpremote connect COM3 ls 2>nul | findstr "main.py" >nul
if %errorlevel% == 0 (
    echo ✓ main.py found on ESP8266
) else (
    echo ✗ main.py not found on ESP8266
)
echo.

echo [4/4] Testing MQTT Connection...
ping -n 1 test.mosquitto.org >nul 2>&1
if %errorlevel% == 0 (
    echo ✓ Can reach test.mosquitto.org
) else (
    echo ✗ Cannot reach MQTT broker
    echo   Check internet connection
)
echo.

echo ========================================
echo Next Steps:
echo ========================================
echo 1. Make sure RFID reader is wired correctly
echo 2. Run: python -m mpremote connect COM3 repl
echo 3. Type: import main
echo 4. Scan an RFID card
echo 5. Check dashboard at http://localhost:3001
echo.
echo For detailed help, see TROUBLESHOOTING.md
echo ========================================
pause
