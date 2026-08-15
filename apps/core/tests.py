from django.test import TestCase
from django.urls import reverse
from .models import Testimonial


class CorePageTests(TestCase):
	def test_home_and_about_pages_load(self):
		self.assertEqual(self.client.get(reverse("home")).status_code, 200)
		self.assertEqual(self.client.get(reverse("about")).status_code, 200)

	def test_active_testimonial_is_rendered_on_home(self):
		Testimonial.objects.create(name="Test client", quote="Great work")
		response = self.client.get(reverse("home"))
		self.assertContains(response, "Test client")
		self.assertContains(response, "Great work")

	def test_testimonial_submission_waits_for_approval(self):
		response = self.client.post(
			reverse("testimonial_create"),
			{"name": "New client", "role": "Business", "quote": "Helpful team"},
		)
		self.assertRedirects(response, reverse("testimonial_create"))
		testimonial = Testimonial.objects.get(name="New client")
		self.assertFalse(testimonial.is_active)
