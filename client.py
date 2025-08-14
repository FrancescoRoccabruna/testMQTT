import paho.mqtt.client as mqtt

def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Connected with result code {reason_code}")
    client.subscribe("prova/#")

def on_message(client, userdata, msg):
    print(f"{msg.topic} {msg.payload.decode()}")

clientA = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
clientA.username_pw_set("guest", "guest")  
clientA.on_connect = on_connect
clientA.on_message = on_message

clientA.connect("localhost", 1883, 60)  
clientA.loop_forever()
