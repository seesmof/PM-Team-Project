from django.http import HttpRequest, HttpResponse, HttpResponseRedirect, JsonResponse
from django.shortcuts import render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm

from config.mongo import totals_collection
from .forms import NewClientForm
from .actions import seed_data
from .models import Client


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
        pass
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

    # Render the template
    return render(request=request, template_name="clicks/totals.html", context=context)


def delete_client(request: HttpRequest, id: int):
    # Get an object with a passed primary key
    client = Client.objects.get(pk=id)
    # Delete the object
    client.delete()
    # Redirect to the status page
    return HttpResponseRedirect(reverse_lazy("status"))


def new_client(request: HttpRequest):
    if request.method == "POST":
        form = NewClientForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse_lazy("status"))
    else:
        form = NewClientForm()

    return render(
        request=request, template_name="clicks/new_client.html", context={"form": form}
    )


def edit_client(request: HttpRequest, id: int):
    client = Client.objects.get(pk=id)
    return HttpResponse(f"Editing client {client.full_name}...")


def chart(request: HttpRequest):
    import plotly.express as px

    average_clicking_speed = [85.7, 70.0, 66.2, 97.1, 5.5]

    fig = px.line(
        x=list(range(1, len(average_clicking_speed) + 1)),
        y=average_clicking_speed,
        title="Sample Interactive Data",
        labels={"x": "X Axis", "y": "Y Axis"},
    )
    chart_html = fig.to_html(full_html=False, include_plotlyjs="cdn")
    return render(
        request=request,
        template_name="clicks/chart.html",
        context={"chart": chart_html},
    )
