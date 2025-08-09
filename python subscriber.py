import paho.mqtt.client as mqtt

# Callback when client connects to broker
def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to broker")
    client.subscribe("test/topic")

# Callback when message is received
def on_message(client, userdata, msg):
    print(f"Received message: {msg.payload.decode()} on topic {msg.topic}")

# Create a new MQTT client with the new API version
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message

# Connect to the local broker
client.connect("localhost", 1883, 60)

# Keep the client running
client.loop_forever()
