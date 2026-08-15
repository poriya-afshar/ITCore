from django.shortcuts import render
from apps.services.models import Service
from apps.portfolio.models import Portfolio
from apps.blog.models import Post
from .models import Testimonial
from .forms import TestimonialForm
from django.contrib import messages
from django.shortcuts import redirect


def home(request):

    services = Service.objects.filter(
        is_active=True
    )
    portfolios = Portfolio.objects.filter(
        is_active=True
    )[:3]
    testimonials = Testimonial.objects.filter(
        is_active=True
    )[:3]
    posts = Post.objects.filter(
        is_active=True
    ).select_related("category")[:3]

    context = {
        "services": services,
        "portfolios": portfolios,
        "testimonials": testimonials,
        "posts": posts,
    }

    return render(
        request,
        "pages/home.html",
        context
    )


def about(request):
    return render(request, "pages/about.html")


def testimonial_create(request):
    form = TestimonialForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        testimonial = form.save(commit=False)
        testimonial.is_active = False
        testimonial.save()
        messages.success(request, "نظر شما ثبت شد و پس از بررسی منتشر می‌شود.")
        return redirect("testimonial_create")
    return render(request, "pages/testimonial_form.html", {"form": form})