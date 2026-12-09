from django.contrib.auth.models import User
from django.db import models


class Client(models.Model):
    full_name = models.CharField(max_length=255, help_text="Повне ім'я клієнта")
    total_clicks = models.PositiveBigIntegerField(help_text="Загальна кількість кліків")
    average_clicking_speed = models.FloatField(
        help_text="Середня швидкість натискання (кліків на хвилину)"
    )
    last_activity = models.DateTimeField(
        auto_now=True, help_text="Останній час активності"
    )

    def __str__(self):
        return f"{self.full_name} наклікав {self.total_clicks} разів, з середньою швидкістю {self.average_clicking_speed} кліків на хвилину."
