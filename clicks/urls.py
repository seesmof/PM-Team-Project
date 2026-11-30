from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("chart/", views.chart, name="chart"),
    path("status/", views.status, name="status"),
    path("totals/", views.totals, name="totals"),
    path("delete/<int:id>", views.delete_client, name="delete"),
    path("edit/<int:id>", views.edit_client, name="edit"),
    path("new_client/", views.new_client, name="new_client"),
]
