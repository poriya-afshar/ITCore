from django.shortcuts import render
from apps.services.models import Service
from apps.portfolio.models import Portfolio
from apps.blog.models import Post
from .models import Testimonial
from .forms import TestimonialForm
from django.contrib import messages
from django.shortcuts import redirect
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.db.models import Q


def assistant(request):
    return render(request, "pages/assistant.html")


@require_POST
def assistant_answer(request):
    """
    A small site-restricted QA endpoint.
    It searches site content (services, posts, portfolio) for matching text.
    If no relevant content is found, it returns a safe refusal message.
    """
    import json

    try:
        payload = json.loads(request.body.decode())
        question = payload.get("question", "").strip()
    except Exception:
        return JsonResponse({"answer": "Invalid request."}, status=400)

    if not question:
        return JsonResponse({"answer": "Please ask a question."})

    # Simple keyword search across title/content fields
    queries = Q()
    for term in question.split():
        queries |= Q(title__icontains=term) | Q(content__icontains=term) | Q(description__icontains=term)

    results = []
    # Search posts
    posts = Post.objects.filter(queries)[:3]
    for p in posts:
        snippet = (p.content or '')[:300]
        results.append(f"Post: {p.title}\n{snippet}")

    # Search services
    services = Service.objects.filter(queries)[:3]
    for s in services:
        snippet = (s.description or '')[:300]
        results.append(f"Service: {s.title}\n{snippet}")

    # Search portfolios
    portfolios = Portfolio.objects.filter(queries)[:3]
    for pf in portfolios:
        snippet = (pf.description or '')[:300]
        results.append(f"Portfolio: {pf.title}\n{snippet}")

    if not results:
        return JsonResponse({"answer": "I can only answer questions based on this site's content."})

    # Compose an answer from found snippets
    answer = "\n\n---\n\n".join(results)
    return JsonResponse({"answer": answer})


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