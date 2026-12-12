import os
import sys
import django

# Додаємо кореневу папку проєкту в шляхи пошуку Python
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from config.mongo import stress_collection

# Очищаємо стару колекцію, якщо вона є
stress_collection.delete_many({})

# Наші дані
methods = [
    {"icon": "🧘", "text": "Глибоке дихання (вдих на 4 секунди, затримка на 4, видих на 4)."},
    {"icon": "🚶", "text": "Прогулянка на свіжому повітрі."},
    {"icon": "🎵", "text": "Прослуховування улюбленої музики."},
    {"icon": "💧", "text": "Випити склянку води та зробити перерву."}
]

# Записуємо в базу
stress_collection.insert_many(methods)
print("Базу даних успішно заповнено!")