from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from orders.models import Order, OrderItem
from .models import Review

@csrf_exempt  # TEMPORARY: allow POSTs while debugging CSRF issues; remove when fixed
@login_required
def add_review(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    order_items = OrderItem.objects.filter(order=order)

    if request.method == "POST":
        # Debugging info: logs tokens to console (remove in production)
        try:
            csrf_token_post = request.POST.get('csrfmiddlewaretoken')
            csrf_cookie = request.COOKIES.get('csrftoken')
            print(f"CSRF POST token: {csrf_token_post} | CSRF cookie: {csrf_cookie}")
        except Exception:
            pass
        product_id = request.POST.get("product_id")
        rating = request.POST.get("rating")
        comment = request.POST.get("comment")

        product_item = get_object_or_404(
            OrderItem,
            order=order,
            product__id=product_id
        )

        Review.objects.create(
            user=request.user,
            order=order,
            product=product_item.product,
            rating=rating,
            comment=comment,
        )

        return redirect("order_list")

    # ✅ CORRECT TEMPLATE PATH
    return render(request, "add_review.html", {
        "order": order,
        "order_items": order_items
    })
