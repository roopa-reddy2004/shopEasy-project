from django.shortcuts import render, redirect
from .models import Product

def home(request):
    products = Product.objects.all()
    print("Products:", products.count())   # <-- Add this line
    return render(request, "home.html", {"products": products})

def add_to_cart(request, product_id):
    cart = request.session.get("cart", {})

    product_id = str(product_id)

    cart[product_id] = cart.get(product_id, 0) + 1

    request.session["cart"] = cart
    request.session.modified = True

    return redirect("cart")