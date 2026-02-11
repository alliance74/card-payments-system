import paho.mqtt.client as mqtt
import json
import time

TEAM_ID = "team_blink01"
MQTT_BROKER = "test.mosquitto.org"

TOPIC_STATUS = f"rfid/{TEAM_ID}/card/status"
TOPIC_TOPUP = f"rfid/{TEAM_ID}/card/topup"
TOPIC_BALANCE = f"rfid/{TEAM_ID}/card/balance"

def on_connect(client, userdata, flags, rc):
    print(f"Connected to MQTT broker with result code {rc}")
    client.subscribe(TOPIC_STATUS)
    client.subscribe(TOPIC_BALANCE)
    client.subscribe(TOPIC_TOPUP)
    print(f"Subscribed to topics:")
    print(f"  - {TOPIC_STATUS}")
    print(f"  - {TOPIC_BALANCE}")
    print(f"  - {TOPIC_TOPUP}")

def on_message(client, userdata, msg):
    print(f"\n[{msg.topic}]")
    try:
        data = json.loads(msg.payload.decode())
        print(json.dumps(data, indent=2))
    except:
        print(msg.payload.decode())

print("=" * 50)
print("MQTT Test Client - Team Blink01")
print("=" * 50)
print(f"Broker: {MQTT_BROKER}")
print("Listening for messages...")
print("=" * 50)

client = mqtt.Client(client_id=f"{TEAM_ID}_test")
client.on_connect = on_connect
client.on_message = on_message

try:
    client.connect(MQTT_BROKER, 1883, 60)
    client.loop_forever()
except KeyboardInterrupt:
    print("\nDisconnecting...")
    client.disconnect()
except Exception as e:
    print(f"Error: {e}")
