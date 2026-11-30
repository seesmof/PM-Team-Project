from datetime import datetime

from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from clicks.models import Client


class ClientTestCase(TestCase):
    def test_create_client(self):
        client = Client.objects.create(
            full_name="Gonzales Rodrigues",
            total_clicks=492,
            average_clicking_speed=43.5,
            last_activity=datetime.now(),
        )

        self.assertEqual(client.full_name, "Gonzales Rodrigues")
        self.assertEqual(client.total_clicks, 492)
        self.assertEqual(client.average_clicking_speed, 43.5)

    def test_update_client(self):
        client = Client.objects.create(
            full_name="Gonzales Rodrigues the Third",
            total_clicks=412,
            average_clicking_speed=94.3,
            last_activity=datetime.now(),
        )

        client.full_name = "Rodrigues Gonzales the Second"
        client.total_clicks = 963
        client.average_clicking_speed = 94.4
        client.save()

        updated_client = Client.objects.get(pk=client.pk)
        self.assertEqual(updated_client.full_name, "Rodrigues Gonzales the Second")
        self.assertEqual(updated_client.total_clicks, 963)
        self.assertEqual(updated_client.average_clicking_speed, 94.4)

    def test_delete_client(self):
        client = Client.objects.create(
            full_name="Rodriguez the Third",
            total_clicks=0,
            average_clicking_speed=0.0,
            last_activity=datetime.now(),
        )
        client.delete()
        with self.assertRaises(Client.DoesNotExist):
            Client.objects.get(full_name="Rodriguez the Third")


class HomePageTests(SimpleTestCase):
    def test_url_exists_at_correct_location(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_url_available_by_name(self):
        response = self.client.get(reverse("new_client"))
        self.assertEqual(response.status_code, 200)

    def test_tempalte_name_correct(self):
        response = self.client.get(reverse("new_client"))
        self.assertTemplateUsed(response, "clicks/new_client.html")

    def test_template_content(self):
        response = self.client.get(reverse("new_client"))
        self.assertContains(response, "<h1>🆕 Новий клієнт</h1>")
        self.assertNotContains(response, "Щось, чого немає на сторінці")
