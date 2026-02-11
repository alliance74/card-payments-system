# RFID Card Management System - Team Blink01

A complete IoT-based RFID card management system with real-time balance tracking and top-up functionality.

## 🎯 Features

- Real-time RFID card scanning
- Balance tracking per card
- Remote top-up via web dashboard
- MQTT-based communication
- WebSocket real-time updates
- Responsive web interface

## 🏗️ System Architecture

```
┌─────────────┐      MQTT       ┌──────────────┐     WebSocket    ┌─────────────┐
│  ESP8266    │ ◄──────────────► │   Node.js    │ ◄───────────────► │   Web       │
│  + MFRC522  │                  │   Backend    │                   │  Dashboard  │
└─────────────┘                  └──────────────┘                   └─────────────┘
```

## 📁 Project Structure

```
team_blink01/
├── backend/              # Node.js backend server
│   ├── server.js        # Express + MQTT + WebSocket server
│   ├── index.html       # Web dashboard
│   └── package.json     # Dependencies
├── esp8266/             # ESP8266 firmware
│   ├── main.py          # Main application code
│   ├── mfrc522.py       # RFID reader library
│   ├── umqtt/           # MQTT client library
│   └── *.bin            # MicroPython firmware
├── tools/               # Utility scripts
│   ├── test_mqtt.py     # MQTT message monitor
│   ├── test_rfid.py     # RFID reader test
│   ├── simulate_card.py # Card scan simulator
│   ├── diagnose.bat     # System diagnostics
│   └── run_esp.bat      # ESP8266 runner
└── docs/                # Documentation
    ├── TROUBLESHOOTING.md
    └── WIRING_GUIDE.md
```

## 🔧 Hardware Requirements

- ESP8266 (NodeMCU or similar)
- MFRC522 RFID Reader Module
- RFID cards (13.56MHz ISO14443A)
- Jumper wires
- USB cable

## 🔌 Wiring Diagram

```
MFRC522 Pin  →  ESP8266 GPIO  →  NodeMCU Pin
─────────────────────────────────────────────
SDA (SS)     →  GPIO 15       →  D8
SCK          →  GPIO 14       →  D5
MOSI         →  GPIO 13       →  D7
MISO         →  GPIO 12       →  D6
RST          →  GPIO 4        →  D2
GND          →  GND           →  GND
3.3V         →  3.3V          →  3.3V (NOT 5V!)
```

⚠️ **IMPORTANT:** Use 3.3V, NOT 5V! 5V will damage the MFRC522 module.

## 🚀 Quick Start

### 1. Flash ESP8266

```bash
# Install esptool
pip install esptool

# Erase flash
python -m esptool --port COM3 erase_flash

# Flash MicroPython firmware
python -m esptool --port COM3 --baud 460800 write_flash --flash_size=detect 0 esp8266/ESP8266_GENERIC-20251209-v1.27.0.bin
```

### 2. Upload ESP8266 Code

```bash
# Install mpremote
pip install mpremote

# Upload files
python -m mpremote connect COM3 cp esp8266/mfrc522.py :mfrc522.py
python -m mpremote connect COM3 cp esp8266/umqtt/simple.py :umqtt/simple.py
python -m mpremote connect COM3 cp esp8266/main.py :main.py
```

### 3. Configure WiFi

Edit `esp8266/main.py` and update:

```python
WIFI_SSID = "YOUR_WIFI_NAME"
WIFI_PASS = "YOUR_WIFI_PASSWORD"
```

### 4. Start Backend Server

```bash
cd backend
npm install
npm start
```

Server will run on `http://localhost:3001`

### 5. Run ESP8266

```bash
python -m mpremote connect COM3 exec "import main"
```

Or use the helper script:
```bash
tools\run_esp.bat
```

### 6. Open Dashboard

Open your browser and navigate to:
```
http://localhost:3001
```

## 📡 MQTT Topics

- `rfid/team_blink01/card/status` - Card scan events
- `rfid/team_blink01/card/topup` - Top-up commands
- `rfid/team_blink01/card/balance` - Balance updates

## 🧪 Testing

### Test RFID Reader
```bash
python -m mpremote connect COM3 exec "import test_rfid"
```

### Monitor MQTT Messages
```bash
cd tools
python test_mqtt.py
```

### Simulate Card Scan
```bash
cd tools
python simulate_card.py
```

### Run Diagnostics
```bash
tools\diagnose.bat
```

## 🔍 Troubleshooting

### ESP8266 Not Connecting
- Check WiFi credentials
- Ensure WiFi is 2.4GHz (ESP8266 doesn't support 5GHz)
- Move closer to router

### Card Not Detected
- Verify wiring (see WIRING_GUIDE.md)
- Check if using 3.3V (not 5V)
- Try different card or closer distance (1-3cm)
- Run `tools/test_rfid.py` to test hardware

### Backend Not Receiving Messages
- Check MQTT broker connection
- Verify ESP8266 is connected to WiFi
- Run `tools/test_mqtt.py` to monitor messages

For detailed troubleshooting, see [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)

## 📚 API Endpoints

### POST /topup
Top-up a card balance

**Request:**
```json
{
  "uid": "A1B2C3D4",
  "amount": 100
}
```

**Response:**
```json
{
  "message": "Top-up command sent"
}
```

## 🛠️ Development

### Backend Dependencies
- express - Web server
- mqtt - MQTT client
- ws - WebSocket server
- cors - CORS middleware

### ESP8266 Dependencies
- umqtt.simple - MQTT client for MicroPython
- mfrc522 - RFID reader library

## 📝 Configuration

### Change MQTT Broker

Edit both files:
- `esp8266/main.py`: `MQTT_BROKER = "your.broker.com"`
- `backend/server.js`: `MQTT_BROKER = "mqtt://your.broker.com"`

### Change Team ID

Update `TEAM_ID` in:
- `esp8266/main.py`
- `backend/server.js`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

MIT License - feel free to use this project for learning and development.

## 👥 Team

Team Blink01 - IoT RFID Card Management System

## 🆘 Support

For issues and questions:
- Check [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)
- Check [docs/WIRING_GUIDE.md](docs/WIRING_GUIDE.md)
- Open an issue on GitHub

## 🎓 Learning Resources

- [ESP8266 Documentation](https://docs.micropython.org/en/latest/esp8266/)
- [MFRC522 Datasheet](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf)
- [MQTT Protocol](https://mqtt.org/)
- [Node.js Express](https://expressjs.com/)

---

Made with ❤️ by Team Blink01
