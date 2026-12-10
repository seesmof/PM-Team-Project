from config import settings
import paho.mqtt.client as mqtt


def on_connect(mqtt_client, userdata, flags, rc):
    if rc == 0:
        print(f"Під'єднався до MQTT успішноі...")
        mqtt_client.subscribe("pm5-watch-data/data")
    else:
        print(f"Не вдалося підключитися, код: {rc}")


def on_message(mqtt_client, userdata, msg):
    print(
        f"Отримано повідомлення від топіку {msg.topic} з таким вмістом: {msg.payload}"
    )


client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message
client.username_pw_set(settings.MQTT_USER, settings.MQTT_PASSWORD)
client.connect(
    host=settings.MQTT_SERVER,
    port=settings.MQTT_PORT,
    keepalive=settings.MQTT_KEEPALIVE,
)
