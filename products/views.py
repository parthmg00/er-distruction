from django.shortcuts import render, get_object_or_404

from .models import Product, Category


def home(request):

    products = Product.objects.all()
    categories = Category.objects.all()
    featured_products = Product.objects.filter(featured=True)

    search = request.GET.get("search")
    category = request.GET.get("category")

    if search:
        products = products.filter(name__icontains=search)

    if category:
        products = products.filter(category_id=category)

    return render(
        request,
        "home.html",
        {
            "products": products,
            "categories": categories,
            "featured_products": featured_products,
        }
    )

    return render(
        request,
        "home.html",
        {
            "products": products,
            "categories": categories,
        }
    )


def product_detail(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    return render(
        request,
        "product_detail.html",
        {
            "product": product
        }
    )