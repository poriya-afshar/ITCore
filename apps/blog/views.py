from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from .models import Post


def post_list(request):
	posts = Post.objects.filter(is_active=True).select_related("category")
	return render(request, "pages/blog.html", {"posts": posts})


def post_detail(request, slug):
	post = get_object_or_404(
		Post.objects.select_related("category"), slug=slug, is_active=True
	)
	related_posts = Post.objects.filter(
		is_active=True,
		category=post.category,
	).exclude(pk=post.pk).select_related("category")[:3]
	return render(
		request,
		"pages/blog_detail.html",
		{
			"post": post,
			"related_posts": related_posts,
			"article_url": request.build_absolute_uri(reverse("blog_detail", args=[post.slug])),
		},
	)

# Create your views here.
