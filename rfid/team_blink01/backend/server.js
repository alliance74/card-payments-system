const express = require("express");
const mqtt = require("mqtt");
const WebSocket = require("ws");
const cors = require("cors");

const TEAM_ID = "team_blink01";
const MQTT_BROKER = "mqtt://test.mosquitto.org";

const TOPIC_STATUS = `rfid/${TEAM_ID}/card/status`;
const TOPIC_TOPUP = `rfid/${TEAM_ID}/card/topup`;
const TOPIC_BALANCE = `rfid/${TEAM_ID}/card/balance`;

const app = express();
app.use(express.json());
app.use(cors());
app.use(express.static(__dirname));

// ============ MQTT ============
const mqttClient = mqtt.connect(MQTT_BROKER, {
    clientId: `${TEAM_ID}_backend`
});

mqttClient.on("connect", () => {
    console.log("MQTT Connected");
    mqttClient.subscribe([TOPIC_STATUS, TOPIC_BALANCE]);
});

// ============ WEBSOCKET ============
const server = app.listen(3001, () => {
    console.log("Server running on port 3001");
});

const wss = new WebSocket.Server({ server });

function broadcast(data) {
    wss.clients.forEach(client => {
        if (client.readyState === WebSocket.OPEN) {
            client.send(JSON.stringify(data));
        }
    });
}

mqttClient.on("message", (topic, message) => {
    const data = JSON.parse(message.toString());
    broadcast({ topic, data });
});

// ============ HTTP ROUTE ============
app.post("/topup", (req, res) => {
    const { uid, amount } = req.body;
    
    const payload = JSON.stringify({ uid, amount });
    
    mqttClient.publish(TOPIC_TOPUP, payload);
    
    res.json({ message: "Top-up command sent" });
});
