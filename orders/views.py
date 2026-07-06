from django.shortcuts import render
from .models import Order
from products.models import Product

def checkout(request):
    cart = request.session.get("cart", {})
    total = 0

    for product_id, quantity in cart.items():
        product = Product.objects.get(id=int(product_id))
        total += product.price * quantity

    if request.method == "POST":
        customer_name = request.POST["customer_name"]
        phone = request.POST["phone"]
        address = request.POST["address"]

        Order.objects.create(
            customer_name=customer_name,
            phone=phone,
            address=address,
            total_amount=total
        )

        # Clear cart after successful order
        request.session["cart"] = {}
        request.session.modified = True

        return render(request, "orders/success.html")

    return render(request, "orders/checkout.html", {
        "total": total
    })