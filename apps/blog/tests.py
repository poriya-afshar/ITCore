from django.test import TestCase
from django.urls import reverse

from .models import Category, Post


class BlogTests(TestCase):
	def test_detail_contains_internal_navigation(self):
		category = Category.objects.create(title="SEO", slug="seo-links")
		post = Post.objects.create(
			category=category,
			title="Internal links",
			slug="internal-links",
			short_description="Internal links",
			content="<p>Content</p>",
		)
		response = self.client.get(reverse("blog_detail", args=[post.slug]))
		self.assertContains(response, reverse("services"))
		self.assertContains(response, reverse("portfolio"))
		self.assertContains(response, reverse("contact"))
		self.assertContains(response, "back-to-top")

	def test_detail_page_shows_related_posts(self):
		category = Category.objects.create(title="Django", slug="django")
		post = Post.objects.create(
			category=category,
			title="First post",
			slug="first-post",
			short_description="First",
			content="First content",
		)
		related = Post.objects.create(
			category=category,
			title="Related post",
			slug="related-post",
			short_description="Related",
			content="Related content",
		)
		response = self.client.get(reverse("blog_detail", args=[post.slug]))
		self.assertContains(response, related.title)
