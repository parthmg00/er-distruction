from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Cart, Wishlist
from products.models import Product


@login_required
def cart_page(request):

    cart_items = Cart.objects.filter(user=request.user)

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    return render(
        request,
        "cart.html",
        {
            "cart_items": cart_items,
            "total": total
        }
    )


@login_required
def add_to_cart(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        item.quantity += 1
        item.save()

    return redirect("cart")


@login_required
def remove_cart(request, id):

    item = Cart.objects.get(id=id)
    item.delete()

    return redirect("cart")


# ===========================
# Wishlist
# ===========================

@login_required
def wishlist(request):

    items = Wishlist.objects.filter(user=request.user)

    return render(
        request,
        "wishlist.html",
        {
            "items": items
        }
    )


@login_required
def add_to_wishlist(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    return redirect("wishlist")


@login_required
def remove_wishlist(request, id):

    item = Wishlist.objects.get(id=id)

    item.delete()

    return redirect("wishlist")