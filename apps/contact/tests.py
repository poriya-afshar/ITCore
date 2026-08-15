from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage


class ContactTests(TestCase):
	def test_contact_form_creates_message(self):
		response = self.client.post(
			reverse("contact"),
			{
				"name": "Test User",
				"phone": "09120000000",
				"email": "test@example.com",
				"service": "",
				"subject": "Test request",
				"message": "Hello",
			},
		)
		self.assertRedirects(response, reverse("contact"))
		self.assertEqual(ContactMessage.objects.count(), 1)

	def test_honeypot_rejects_filled_hidden_field(self):
		response = self.client.post(
			reverse("contact"),
			{
				"name": "Bot",
				"phone": "09120000000",
				"subject": "Spam",
				"message": "Spam",
				"website": "https://example.com",
			},
		)
		self.assertEqual(response.status_code, 200)
		self.assertEqual(ContactMessage.objects.count(), 0)
