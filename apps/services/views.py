from django.shortcuts import render
from .models import Service
from django.shortcuts import get_object_or_404


def service_list(request):
    services = Service.objects.filter(
        is_active=True
    )

    context = {
        "services": services
    }

    return render(
        request,
        "pages/services.html",
        context
    )


def service_detail(request, slug):
    service = get_object_or_404(
        Service,
        slug=slug,
        is_active=True
    )

    context = {
        "service": service
    }

    return render(
        request,
        "pages/service_detail.html",
        context
    )
