import paho.mqtt.client as mqtt

# Callback when connected
def on_connect(client, userdata, flags, reason_code, properties=None):
    print("Connected to broker")
    # Publish message after connection
    client.publish("test/topic", "Hello from Python Publisher")

# Create a new MQTT client with the new API version
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect

# Connect to the local broker
client.connect("localhost", 1883, 60)

# Process network traffic and callbacks
client.loop_start()

# Give it time to send the message before stopping
import time
time.sleep(2)
client.loop_stop()
