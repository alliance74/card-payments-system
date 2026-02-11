@echo off
echo ========================================
echo Starting ESP8266 RFID System
echo ========================================
echo.
echo Connecting to ESP8266...
echo After connection, the ESP will:
echo 1. Connect to WiFi (RCA)
echo 2. Connect to MQTT broker
echo 3. Start scanning for cards
echo.
echo Hold an RFID card near the reader to test
echo Check dashboard at: http://localhost:3001
echo.
echo Press Ctrl+C to stop
echo ========================================
echo.
python -m mpremote connect COM3 exec "import main"
pause
