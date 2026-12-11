from config import settings
import paho.mqtt.client as mqtt


def maksym_on_connect(mqtt_client, userdata, flags, rc): ...


def oleh_on_connect(mqtt_client, userdata, flags, rc):
    if rc == 0:
        print(f"Під'єднався до MQTT Олега успішноі...")
        mqtt_client.subscribe(settings.OLEH_ENDPOINT_NAME)
    else:
        print(f"Не вдалося підключитися, код: {rc}")


def on_message(mqtt_client, userdata, msg):
    print(
        f"Отримано повідомлення від топіку {msg.topic} з таким вмістом: {msg.payload}"
    )


# Oleh's MQTT client
oleh_client = mqtt.Client()
oleh_client.on_connect = oleh_on_connect
oleh_client.on_message = on_message
oleh_client.username_pw_set(settings.MQTT_USER, settings.MQTT_PASSWORD)
# oleh_client.connect(
#    host=settings.MQTT_SERVER,
#    port=settings.MQTT_PORT,
#    keepalive=settings.MQTT_KEEPALIVE,
# )

# Maksym's MQTT client
