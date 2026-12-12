from config import settings
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from datetime import datetime
import plotly.express as px
import random
from config.mongo import stress_collection

from config.mongo import totals_collection, user_stats_collection
from .actions import seed_data
from .forms import NewClientForm
from .models import Client, MQTT_Message
from .mqtt import oleh_client


def index(request: HttpRequest) -> HttpResponse:
    # Render the template.
    return render(request=request, template_name="clicks/index.html", context={})


def status(request: HttpRequest) -> HttpResponse:
    # Fill in the database with 3 random objects unless already created
    try:
        clients = Client.objects.all()
        if not clients:
            seed_data()
    except:
        print("Could not fetch users.")
    # Define context and add the mock data to it.
    context = {"users": clients or Client.objects.all() or {}}
    # Render the template.
    return render(request=request, template_name="clicks/status.html", context=context)


def totals(request: HttpRequest):
    # Retreive all clients
    all_clients = list(Client.objects.all())
    # Sum up all the clicks
    total_clicks = sum(client.total_clicks for client in all_clients)
    # Calculate an average of clients' clicking speed
    average_clicking_speed = sum(
        client.average_clicking_speed for client in all_clients
    ) / len(all_clients)

    # Create a document or update an existing one
    retreived_document = totals_collection.find_one()
    if retreived_document is not None:
        update_operation = {
            "$set": {
                "total_clicks": total_clicks,
                "average_clicking_speed": average_clicking_speed,
            }
        }
        result = totals_collection.update_one({}, update_operation)
    else:
        retreived_document = totals_collection.insert_one(
            {
                "total_clicks": total_clicks,
                "average_clicking_speed": average_clicking_speed,
            }
        )

    # Fetch data from Mongo
    all_user_stats = list(user_stats_collection.find())
    # Create a figure with X for timestamps and Y for addition or subtraction
    figure = px.line(
        x=[doc["timestamp"] for doc in all_user_stats],
        y=[1 if doc["operation_type"] == "Add" else -1 for doc in all_user_stats],
        title="Графік створення або видалення користувачів",
        labels={"x": "Дата", "y": "Створення / Видалення"},
    )
    # Make the background white
    figure.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    # Convert the chart to HTML for easy rendering
    chart_html = figure.to_html(full_html=False, include_plotlyjs="cdn")

    # Define context either from the database document:
    retreived_document = totals_collection.find_one()
    if retreived_document is not None:
        context = {
            "total_clicks": retreived_document["total_clicks"],
            "average_clicking_speed": retreived_document["average_clicking_speed"],
        }
    # Or from the calculated variables
    else:
        context = {
            "total_clicks": total_clicks,
            "average_clicking_speed": average_clicking_speed,
        }

    # Add the chart to context
    context["chart"] = chart_html

    # Render the template
    return render(request=request, template_name="clicks/totals.html", context=context)


def delete_client(request: HttpRequest, id: int):
    # Get an object with a passed primary key
    client = Client.objects.get(pk=id)
    # Delete the object
    client.delete()
    # Add a Mongo document
    user_stats_collection.insert_one(
        {"operation_type": "Delete", "timestamp": datetime.now()}
    )
    # Redirect to the status page
    return redirect("status")


def new_client(request: HttpRequest):
    # If the action was to send a form
    if request.method == "POST":
        # Get the form with user data
        form = NewClientForm(request.POST)
        # Check if it's all valid
        if form.is_valid():
            # Create a new object
            form.save()
            # Add a new document in the
            user_stats_collection.insert_one(
                {"operation_type": "Add", "timestamp": datetime.now()}
            )
            # Redirect user to status page
            return redirect("status")
    # If the user only requests a page
    else:
        # Give them a blank form
        form = NewClientForm()

    # Render the page
    return render(
        request=request, template_name="clicks/new_client.html", context={"form": form}
    )


def update_client(request: HttpRequest, id: int):
    client = Client.objects.get(pk=id)

    if request.method == "POST":
        form = NewClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            return redirect("status")
    else:
        form = NewClientForm(instance=client)

    context = {"form": form, "client": client}
    return render(request, "clicks/update_client.html", context)


def send_oleh_mqtt(request: HttpRequest):
    # Generate smart watch data
    temperature = random.uniform(33, 41)
    heart_rate = random.randint(60, 100)
    steps_number = random.randint(1_000, 20_000)

    # Form a payload
    data = "|".join([f"{temperature:.2f}", str(heart_rate), str(steps_number)])
    # Publish these changes into the server
    rc, mid = oleh_client.publish(topic=settings.OLEH_ENDPOINT_NAME, payload=data)

    # Save the message
    mqtt_message = MQTT_Message(payload=data, owner=MQTT_Message.OwnerChoices.OLEH)
    mqtt_message.save()

    # Redirect to Oleh's MQTT page
    return redirect("view_oleh_mqtt")


def view_oleh_mqtt(request: HttpRequest):
    # Try getting the data from database
    try:
        data = MQTT_Message.objects.filter(owner=MQTT_Message.OwnerChoices.OLEH).latest(
            "created_at"
        )
        temperature, heart_rate, steps_number = data.payload.split("|")
    # If it doesn't exist, fall back to default values
    except:
        temperature = "36.7"
        heart_rate = "70"
        steps_number = "0"

    # Define context
    context = {
        "temp": temperature,
        "heart_rate": heart_rate,
        "number_of_steps_today": steps_number,
    }
    # Render a page
    return render(request, "clicks/view_oleh_mqtt.html", context)

def jokes_view(request):
    # Дістаємо всі методи з бази даних
    methods_from_db = list(stress_collection.find())

    # Передаємо їх у шаблон
    context = {
        "methods": methods_from_db
    }
    return render(request, "clicks/jokes.html", context)