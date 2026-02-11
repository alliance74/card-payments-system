import paho.mqtt.client as mqtt
import json
import time

TEAM_ID = "team_blink01"
MQTT_BROKER = "test.mosquitto.org"
TOPIC_STATUS = f"rfid/{TEAM_ID}/card/status"

print("=" * 50)
print("Simulating RFID Card Scan")
print("=" * 50)

# Simulate a card scan
test_card = {
    "uid": "A1B2C3D4",
    "balance": 100
}

client = mqtt.Client(client_id=f"{TEAM_ID}_simulator")

try:
    print(f"Connecting to {MQTT_BROKER}...")
    client.connect(MQTT_BROKER, 1883, 60)
    client.loop_start()
    
    time.sleep(2)
    
    print(f"\nPublishing to: {TOPIC_STATUS}")
    print(f"Data: {json.dumps(test_card, indent=2)}")
    
    result = client.publish(TOPIC_STATUS, json.dumps(test_card))
    
    if result.rc == 0:
        print("\n✓ Message published successfully!")
        print("\nCheck your dashboard at http://localhost:3001")
    else:
        print(f"\n✗ Failed to publish message. Error code: {result.rc}")
    
    time.sleep(2)
    client.loop_stop()
    client.disconnect()
    
except Exception as e:
    print(f"Error: {e}")

print("=" * 50)
