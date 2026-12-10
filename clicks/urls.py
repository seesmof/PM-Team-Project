from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("status/", views.status, name="status"),
    path("totals/", views.totals, name="totals"),
    path("update/<int:id>", views.update_client, name="update"),
    path("delete/<int:id>", views.delete_client, name="delete"),
    path("new_client/", views.new_client, name="new_client"),
    path("oo_mqtt/", views.oo_mqtt, name="oo_mqtt"),
    path("send_oo_mqtt/", views.send_oo_mqtt, name="send_oo_mqtt"),
]
