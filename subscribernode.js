// Import MQTT
const mqtt = require('mqtt');

// Connect to your local broker
const client = mqtt.connect('mqtt://localhost:1883');

// When connected
client.on('connect', () => {
    console.log('Subscriber connected to broker');
    client.subscribe('test/topic', (err) => {
        if (!err) {
            console.log('Subscribed to test/topic');
        }
    });
});

// When message received
client.on('message', (topic, message) => {
    console.log(`Received on ${topic}: ${message.toString()}`);
});