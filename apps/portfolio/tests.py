from django.test import TestCase
from django.urls import reverse

from .models import Portfolio


class PortfolioPageTests(TestCase):
	def test_detail_contains_project_navigation(self):
		portfolio = Portfolio.objects.create(
			title="Test project",
			slug="test-project",
			short_description="A test project",
			description="Project details",
			image="portfolio/test-project.png",
			category="برنامه‌نویسی",
			technologies="Django",
		)
		Portfolio.objects.create(
			title="Related project",
			slug="related-project",
			short_description="A related project",
			description="Related project details",
			image="portfolio/related-project.png",
			category="برنامه‌نویسی",
		)
		response = self.client.get(reverse("portfolio_detail", args=[portfolio.slug]))
		self.assertEqual(response.status_code, 200)
		self.assertContains(response, "نمونه‌کارهای مرتبط")
		self.assertContains(response, "درخواست پروژه مشابه")
