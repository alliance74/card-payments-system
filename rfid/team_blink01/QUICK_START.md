# Quick Start Guide

## 🚀 Running the System

### Option 1: Automated Start (Recommended)

Simply double-click:
```
START_SYSTEM.bat
```

This will:
1. Start the backend server
2. Start the ESP8266
3. Open the dashboard in your browser

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
npm start
```

**Terminal 2 - ESP8266:**
```bash
python -m mpremote connect COM3 exec "import main"
```

**Browser:**
```
http://localhost:3001
```

## ✅ System Check

Run diagnostics:
```bash
tools\diagnose.bat
```

## 🧪 Testing

### 1. Test RFID Hardware
```bash
python -m mpremote connect COM3 exec "import test_rfid"
```
Hold a card near the reader - you should see the UID printed.

### 2. Simulate Card Scan
```bash
cd tools
python simulate_card.py
```
Check if the card appears on the dashboard.

### 3. Monitor MQTT
```bash
cd tools
python test_mqtt.py
```
Watch for messages when scanning cards.

## 📱 Using the Dashboard

1. **Scan a Card**: Hold RFID card near reader (2-3cm distance)
2. **View Balance**: Card UID and balance appear automatically
3. **Top Up**: Enter amount and click "Top Up" button
4. **Confirm**: New balance updates in real-time

## ⚠️ Common Issues

### "Cannot connect to COM3"
- Close Arduino IDE, Thonny, or any serial monitor
- Unplug and replug ESP8266
- Check Device Manager for correct COM port

### "Card not detected"
- Verify wiring (see docs/WIRING_GUIDE.md)
- Check 3.3V power (NOT 5V!)
- Move card closer (1-3cm)
- Try different card

### "Backend not starting"
- Check if port 3001 is available
- Run: `npm install` in backend folder
- Check for error messages

### "WiFi not connecting"
- Verify WiFi credentials in esp8266/main.py
- Ensure 2.4GHz WiFi (ESP8266 doesn't support 5GHz)
- Move ESP8266 closer to router

## 📊 Expected Output

### ESP8266 Console:
```
WiFi Connected: ('10.12.75.39', '255.255.252.0', '10.12.72.1', '8.8.8.8')
ESP Ready
```

### Backend Console:
```
Server running on port 3001
MQTT Connected
Subscribed to topics:
  - rfid/team_blink01/card/status
  - rfid/team_blink01/card/balance
```

### Dashboard:
- Connection status: ✓ Connected to server
- Card UID appears when scanned
- Balance updates in real-time

## 🎯 Next Steps

1. Test with multiple cards
2. Customize the dashboard (backend/index.html)
3. Add database for persistent storage
4. Implement user authentication
5. Add transaction history

## 📚 More Help

- Full documentation: [README.md](README.md)
- Troubleshooting: [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)
- Wiring guide: [docs/WIRING_GUIDE.md](docs/WIRING_GUIDE.md)
