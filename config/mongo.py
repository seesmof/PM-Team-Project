from pymongo import MongoClient
from config import settings

client = MongoClient(settings.MONGO_URI)
database = client.get_database("clicks")
totals_collection = database.get_collection("totals")
user_stats_collection = database.get_collection("user_stats")
stress_collection = database.get_collection("stress_methods")
