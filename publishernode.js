// Import MQTT
const mqtt = require('mqtt');

// Connect to your local broker
const client = mqtt.connect('mqtt://localhost:1883');

// When connected
client.on('connect', () => {
    console.log('Publisher connected to broker');
    client.publish('test/topic', 'Hello from Node.js!');
});
