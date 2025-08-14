from flask import Flask, render_template, request, redirect
import paho.mqtt.client as mqtt

app = Flask(__name__)
BROKER = "localhost"
PORT = 1883
CLIENT_ID = "dashboard"


mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
mqtt_client.username_pw_set("guest", "guest")

richieste_in_attesa = []

topic: str

def on_message(client, userdata, msg):
    richiesta = msg.payload.decode()
    if msg.topic.split("/")[-1] == "chk":
        richieste_in_attesa.append((msg.topic.split("/")[-1], richiesta))
        print(f"[DASHBOARD] Nuova richiesta da {msg.topic}: {richiesta}")
        global topic
        topic = "/".join(msg.topic.split("/")[:3])+"/ans"

mqtt_client.on_message = on_message
mqtt_client.connect(BROKER, PORT, 60)
#mqtt_client.subscribe("obedge/test/test2/chk")
mqtt_client.subscribe("obedge/#")

mqtt_client.loop_start()

@app.route("/")
def home():
    return render_template('index.html', richieste=richieste_in_attesa)

@app.route("/rispondi/<id_cliente>/<decisione>")
def rispondi(id_cliente, decisione):
    #mqtt_client.publish(f"risposte/{id_cliente}", decisione)
    decisione = '{"x":"' + decisione + '"}'
    mqtt_client.publish(topic, decisione)
    global richieste_in_attesa
    richieste_in_attesa = [r for r in richieste_in_attesa if r[0] != id_cliente]
    return redirect("/")


