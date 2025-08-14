import paho.mqtt.client as mqtt
import time


CLIENT_ID = "cliente2"
BROKER = "10.0.0.150"
PORT = 1883
relay_path = "/sys/class/ionopi/relay/o"
relay: int


def on_message(client, userdata, msg):
    print(f"[CLIENT] Risposta ricevuta: {msg.payload.decode()}")
    if msg.payload.decode() == "accetta":
        with open(relay_path + str(relay), "w") as f:
            f.write("1")
            print("relay chiuso")
        time.sleep(5)
        with open(relay_path + str(relay), "w") as f:
            f.write("0")
            print("relay aperto")
    client.disconnect()

relay = int(input())

if relay >= 0 and relay < 5:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.username_pw_set("test", "test")
    client.on_message = on_message

    client.connect(BROKER, PORT, 60)
    client.subscribe(f"risposte/{CLIENT_ID}")

    richiesta = "Chiudere il relay " + str(relay) + "?"
    client.publish(f"richieste/{CLIENT_ID}", richiesta)
    print(f"[CLIENT] Inviata richiesta: {richiesta}")

    client.loop_forever()
else:
    print("inserisci un valore valido")
