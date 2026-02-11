import network
import time
import json
from umqtt.simple import MQTTClient
from mfrc522 import MFRC522
from machine import Pin, SPI

import utils.transport
import utils.session
# ============ CONFIG ============
WIFI_SSID = "RCA"
WIFI_PASS = "@RcaNyabihu2023"

MQTT_BROKER = "test.mosquitto.org"
TEAM_ID = "team_blink01"

TOPIC_STATUS = f"rfid/{TEAM_ID}/card/status"
TOPIC_TOPUP = f"rfid/{TEAM_ID}/card/topup"
TOPIC_BALANCE = f"rfid/{TEAM_ID}/card/balance"

client_id = f"{TEAM_ID}_esp"

# ============ WIFI CONNECT ============
def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(WIFI_SSID, WIFI_PASS)
    while not wlan.isconnected():
        time.sleep(1)
    print("WiFi Connected:", wlan.ifconfig())

# ============ MQTT CALLBACK ============
def on_message(topic, msg):
    print("Received:", topic, msg)
    data = json.loads(msg)
    
    uid = data["uid"]
    amount = data["amount"]
    
    if uid in balances:
        balances[uid] += amount
        
        payload = json.dumps({
            "uid": uid,
            "new_balance": balances[uid]
        })
        
        client.publish(TOPIC_BALANCE, payload)

# ============ RFID SETUP ============
# ESP8266 SPI pins: SCK=14(D5), MOSI=13(D7), MISO=12(D6), CS=15(D8), RST=4(D2)
rdr = MFRC522(sck=14, mosi=13, miso=12, rst=4, cs=15)

balances = {}

# ============ MAIN ============
connect_wifi()

client = MQTTClient(client_id, MQTT_BROKER)
client.set_callback(on_message)
client.connect()
client.subscribe(TOPIC_TOPUP)

print("ESP Ready")

while True:
    client.check_msg()
    
    (stat, tag_type) = rdr.request(rdr.REQIDL)
    if stat == rdr.OK:
        (stat, raw_uid) = rdr.anticoll(0x93)
        if stat == rdr.OK:
            uid = "".join(["%02X" % x for x in raw_uid])
            
            if uid not in balances:
                balances[uid] = 0
            
            payload = json.dumps({
                "uid": uid,
                "balance": balances[uid]
            })
            
            client.publish(TOPIC_STATUS, payload)
            time.sleep(2)
