from django.shortcuts import render
from .models import Portfolio
from django.shortcuts import get_object_or_404


def portfolio_list(request):
    portfolios = Portfolio.objects.filter(
        is_active=True
    )

    context = {
        "portfolios": portfolios
    }

    return render(
        request,
        "pages/portfolio.html",
        context
    )


def portfolio_detail(request, slug):
    portfolio = get_object_or_404(
        Portfolio,
        slug=slug,
        is_active=True
    )

    context = {
        "portfolio": portfolio
    }

    return render(
        request,
        "pages/portfolio_detail.html",
        context
    )
