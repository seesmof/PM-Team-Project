from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("status/", views.status, name="status"),
    path("totals/", views.totals, name="totals"),
    path("update/<int:id>", views.update_client, name="update"),
    path("delete/<int:id>", views.delete_client, name="delete"),
    path("new_client/", views.new_client, name="new_client"),
    path("view_oleh_mqtt/", views.view_oleh_mqtt, name="view_oleh_mqtt"),
    path("send_oleh_mqtt/", views.send_oleh_mqtt, name="send_oleh_mqtt"),
    path("jokes/", views.jokes_view, name="jokes_view"),
]
