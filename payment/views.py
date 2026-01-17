import razorpay
from django.conf import settings
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Payment

client = razorpay.Client(
    auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
)

@login_required
def checkout(request):
    amount = 50000  # ₹500 = 50000 paise (example)

    order = client.order.create({
        "amount": amount,
        "currency": "INR",
        "payment_capture": 1
    })

    Payment.objects.create(
        user=request.user,
        order_id=order["id"],
        amount=amount,
        status="PENDING"
    )

    return render(request, "checkout.html", {
        "order_id": order["id"],
        "amount": amount,
        "razorpay_key": settings.RAZORPAY_KEY_ID
    })


@login_required
def payment_success(request):
    payment_id = request.GET.get("razorpay_payment_id")
    order_id = request.GET.get("razorpay_order_id")

    payment = Payment.objects.get(order_id=order_id)
    payment.payment_id = payment_id
    payment.status = "SUCCESS"
    payment.save()

    return render(request, "success.html")
