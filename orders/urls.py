from django.urls import path
from . import views

urlpatterns = [

    # 🛒 CART CHECKOUT (ADD THIS)
    path('checkout/', views.checkout_view, name='checkout_view'),

    # ⚡ BUY NOW CHECKOUT
    path('checkout/<int:product_id>/', views.buy_now_checkout, name='buy_now_checkout'),

    # 📦 ORDER FLOW
    path('place-order/', views.place_order, name='place_order'),
    path('success/<int:order_id>/', views.order_success, name='order_success'),

    # 📄 ORDER HISTORY
    path('my-orders/', views.order_list, name='order_list'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),

    path('start-payment/', views.start_payment, name='start_payment'),
    path('payment-success/', views.payment_success, name='payment_success'),
    
]
