from django.db import models


class Client(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="Повне ім'я")
    total_clicks = models.PositiveBigIntegerField(
        verbose_name="Загальна кількість кліків"
    )
    average_clicking_speed = models.FloatField(
        help_text="Вимірюється у натисканнях за хвилину.",
        verbose_name="Середня швидкість натискання",
    )
    last_activity = models.DateTimeField(
        auto_now=True,
        help_text="Вказується час та дата, коли користувач востаннє був у мережі.",
        verbose_name="Час останної активності",
    )

    def __str__(self):
        return f"{self.full_name} наклікав {self.total_clicks} разів, з середньою швидкістю {self.average_clicking_speed} кліків на хвилину."


class MQTT_Message(models.Model):
    payload = models.CharField(
        help_text="Це має бути повідомлення за протоколом MQTT",
        verbose_name="Повідомлення",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата додання",
        help_text="Це дата, у яку було отримано повідомлення",
    )

    def __str__(self):
        return f'Повідомлення зі вмістом "{self.payload}"'
