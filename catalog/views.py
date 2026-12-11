from django.shortcuts import render
from django.db.models import Q
from .models import Product


def home(request):
    query = request.GET.get("q", "").strip()
    products = Product.objects.filter(is_active=True)

    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(category__icontains=query)
        )

    return render(
        request,
        "catalog/index3.html",
        {
            "query": query,
            "products": products,
        },
    )
