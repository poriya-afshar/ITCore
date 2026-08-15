from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Post


class PostSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        return Post.objects.filter(is_active=True).select_related("category")

    def lastmod(self, obj):
        return obj.created_at

    def location(self, obj):
        return reverse("blog_detail", args=[obj.slug])