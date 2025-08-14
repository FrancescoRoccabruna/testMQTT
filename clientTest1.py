import paho.mqtt.client as mqtt


CLIENT_ID = "cliente1"
BROKER = "localhost"
PORT = 1883
relay: int

def on_message(client, userdata, msg):
    print(f"[CLIENT] Risposta ricevuta: {msg.payload.decode()}")



relay = input()

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set("guest", "guest")
client.on_message = on_message

client.connect(BROKER, PORT, 60)
client.subscribe(f"risposte/{CLIENT_ID}")

richiesta = "Aprire cancello?"
client.publish(f"richieste/{CLIENT_ID}", richiesta)
print(f"[CLIENT] Inviata richiesta: {richiesta}")

client.loop_forever()
