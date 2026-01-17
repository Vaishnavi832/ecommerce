# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.decorators import login_required
# from cart.models import CartItem,Cart
# from .models import Order, OrderItem
# from payment.models import Product


# @login_required
# def checkout_view(request):
#     try:
#         cart = Cart.objects.get(user=request.user)  # <-- Capital C
#         cart_items = cart.items.all()
#     except Cart.DoesNotExist:
#         cart_items = []

#     if not cart_items:
#         return redirect('cart_view')

#     total = sum(item.subtotal() for item in cart_items)

#     return render(request, 'orders/checkout.html', {
#         'cart_items': cart_items,
#         'total': total
#     })



# @login_required
# def place_order(request):
#     if request.method == 'POST':

#         buy_now = request.GET.get('buy_now')

#         # 🔥 BUY NOW FLOW
#         if buy_now:
#             product = get_object_or_404(Product, id=request.GET.get('product_id'))
#             total = product.price

#             order = Order.objects.create(
#                 user=request.user,
#                 full_name=request.POST.get('full_name'),
#                 address=request.POST.get('address'),
#                 city=request.POST.get('city'),
#                 state=request.POST.get('state'),
#                 pincode=request.POST.get('pincode'),
#                 phone=request.POST.get('phone'),
#                 total_amount=total,
#                 is_paid=False
#             )

#             OrderItem.objects.create(
#                 order=order,
#                 product=product,
#                 quantity=1,
#                 price=product.price
#             )

#             return redirect('order_success', order_id=order.id)

#         # 🛒 NORMAL CART FLOW (Already Working)
#         try:
#             cart = Cart.objects.get(user=request.user)
#             cart_items = cart.items.all()
#         except Cart.DoesNotExist:
#             return redirect('cart_view')

#         if not cart_items:
#             return redirect('cart_view')

#         total = sum(item.subtotal() for item in cart_items)

#         order = Order.objects.create(
#             user=request.user,
#             full_name=request.POST.get('full_name'),
#             address=request.POST.get('address'),
#             city=request.POST.get('city'),
#             state=request.POST.get('state'),
#             pincode=request.POST.get('pincode'),
#             phone=request.POST.get('phone'),
#             total_amount=total,
#             is_paid=False
#         )

#         for item in cart_items:
#             OrderItem.objects.create(
#                 order=order,
#                 product=item.product,
#                 quantity=item.quantity,
#                 price=item.product.price
#             )

#         cart_items.delete()

#         return redirect('order_success', order_id=order.id)




# @login_required
# def order_success(request, order_id):
#     order = get_object_or_404(Order, id=order_id, user=request.user)
#     order_items = order.items.all()   # ✅ get all order items
#     return render(request, 'orders/order_success.html', {
#         'order': order,
#         'order_items': order_items
#     })


# @login_required
# def order_list(request):
#     orders = Order.objects.filter(user=request.user).order_by('-created_at')
#     return render(request, 'orders/order_list.html', {'orders': orders})


# @login_required
# def order_detail(request, order_id):
#     order = get_object_or_404(Order, id=order_id, user=request.user)
#     return render(request, 'orders/order_detail.html', {'order': order})


# @login_required
# def buy_now_checkout(request, product_id):
#     product = get_object_or_404(Product, id=product_id)

#     # Fake cart item like structure
#     cart_items = [{
#         'product': product,
#         'quantity': 1,
#         'subtotal': product.price
#     }]

#     total = product.price

#     return render(request, 'orders/checkout.html', {
#         'cart_items': cart_items,
#         'total': total,
#         'buy_now': True,
#         'product_id': product.id
#     })
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from cart.models import Cart, CartItem
from .models import Order, OrderItem
from products.models import Product   # ✅ CORRECT PLACE FOR PRODUCT


# =========================
# CART CHECKOUT
# =========================
@login_required
def checkout_view(request):
    try:
        cart = Cart.objects.get(user=request.user)
        cart_items = cart.items.all()
    except Cart.DoesNotExist:
        cart_items = []

    if not cart_items:
        return redirect('cart_view')

    total = sum(item.subtotal() for item in cart_items)

    return render(request, 'orders/checkout.html', {
        'cart_items': cart_items,
        'total': total
    })


# =========================

@login_required
def buy_now_checkout(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    # Fake cart structure for Buy Now
    cart_items = [{
        'product': product,
        'quantity': 1,
        'subtotal': product.price
    }]

    total = product.price

    return render(request, 'orders/checkout.html', {
        'cart_items': cart_items,
        'total': total,
        'buy_now': True,
        'product_id': product.id
    })


# =========================
# PLACE ORDER (CART + BUY NOW)
# =========================
@login_required
def place_order(request):
    if request.method != 'POST':
        return redirect('checkout')

    buy_now = request.POST.get('buy_now')

    # 🔥 BUY NOW FLOW
    if buy_now:
        product_id = request.POST.get('product_id')
        product = get_object_or_404(Product, id=product_id)
        total = product.price

        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get('full_name'),
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            state=request.POST.get('state'),
            pincode=request.POST.get('pincode'),
            phone=request.POST.get('phone'),
            total_amount=total,
            is_paid=False
        )

        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=1,
            price=product.price
        )

        return redirect('order_success', order_id=order.id)

    # 🛒 CART FLOW
    try:
        cart = Cart.objects.get(user=request.user)
        cart_items = cart.items.all()
    except Cart.DoesNotExist:
        return redirect('cart_view')

    if not cart_items:
        return redirect('cart_view')

    total = sum(item.subtotal() for item in cart_items)

    order = Order.objects.create(
        user=request.user,
        full_name=request.POST.get('full_name'),
        address=request.POST.get('address'),
        city=request.POST.get('city'),
        state=request.POST.get('state'),
        pincode=request.POST.get('pincode'),
        phone=request.POST.get('phone'),
        total_amount=total,
        is_paid=False
    )

    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )

    cart_items.delete()

    return redirect('order_success', order_id=order.id)


# =========================
# ORDER SUCCESS
# =========================
@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    order_items = order.items.all()

    # Calculate subtotal for each item
    for item in order_items:
        item.subtotal = item.quantity * item.price  # add subtotal attribute dynamically

    return render(request, 'orders/order_success.html', {
        'order': order,
        'order_items': order_items
    })



# =========================
# ORDER LIST
# =========================
@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})


# =========================
# ORDER DETAIL
# =========================
@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


import razorpay
from django.http import JsonResponse
from django.conf import settings
import json

client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

@login_required
def start_payment(request):
    data = json.loads(request.body)
    amount = int(float(data['amount']) * 100)  # rupees → paise

    order = client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": 1
    })

    request.session['razorpay_order_id'] = order['id']

    return JsonResponse({
        "order_id": order['id'],
        "amount": amount,
        "key": settings.RAZORPAY_KEY_ID
    })
@login_required
def payment_success(request):
    razorpay_payment_id = request.GET.get('razorpay_payment_id')
    razorpay_order_id = request.GET.get('razorpay_order_id')

    cart = Cart.objects.get(user=request.user)
    cart_items = cart.items.all()

    total = sum(item.subtotal() for item in cart_items)

    order = Order.objects.create(
        user=request.user,
        full_name=request.user.username,
        address="Temp Address",
        city="Temp City",
        state="Temp State",
        pincode="000000",
        phone="0000000000",
        total_amount=total,
        razorpay_order_id=razorpay_order_id,
        razorpay_payment_id=razorpay_payment_id,
        is_paid=True
    )

    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )

    cart.items.all().delete()

    return redirect('order_success', order_id=order.id)

