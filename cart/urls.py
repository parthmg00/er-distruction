from django.urls import path
from . import views

urlpatterns = [

    path(
        "cart/",
        views.cart_page,
        name="cart"
    ),

    path(
        "add-to-cart/<int:product_id>/",
        views.add_to_cart,
        name="add_to_cart"
    ),

    path(
        "remove/<int:id>/",
        views.remove_cart,
        name="remove_cart"
    ),

    # Wishlist

    path(
        "wishlist/",
        views.wishlist,
        name="wishlist"
    ),

    path(
        "add-to-wishlist/<int:product_id>/",
        views.add_to_wishlist,
        name="add_to_wishlist"
    ),

    path(
        "remove-wishlist/<int:id>/",
        views.remove_wishlist,
        name="remove_wishlist"
    ),

]