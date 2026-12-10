from django.contrib import admin

from .models import Client, MQTT_Message

admin.site.register(Client)
admin.site.register(MQTT_Message)
