@echo off
echo Connecting to ESP8266 on COM3...
echo Press Ctrl+C to exit
echo.
python -m mpremote connect COM3 repl
