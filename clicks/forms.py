from django import forms

from .models import Client


class NewClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ["full_name", "total_clicks", "average_clicking_speed"]
