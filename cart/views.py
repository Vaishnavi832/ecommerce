# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.decorators import login_required
# from products.models import Product
# from .models import Cart, CartItem


# @login_required
# def add_to_cart(request, product_id):
#     product = get_object_or_404(Product, id=product_id)
#     cart, _ = Cart.objects.get_or_create(user=request.user)

#     cart_item, created = CartItem.objects.get_or_create(
#         cart=cart,
#         product=product,
#         defaults={'quantity': 1}
#     )

#     if not created:
#         cart_item.quantity += 1

#     cart_item.save()
#     return redirect('cart_view')




# @login_required
# def cart_view(request):
#     cart, created = Cart.objects.get_or_create(user=request.user)
#     items = cart.items.all()   # ✅ FIXED
#     total = cart.total_price()

#     return render(request, 'cart/cart.html', {
#         'cart': cart,
#         'items': items,
#         'total': total
#     })


# @login_required
# def increase_quantity(request, item_id):
#     item = get_object_or_404(CartItem, id=item_id)
#     item.quantity += 1
#     item.save()
#     return redirect('cart_view')


# @login_required
# def decrease_quantity(request, item_id):
#     item = get_object_or_404(CartItem, id=item_id)

#     if item.quantity > 1:
#         item.quantity -= 1
#         item.save()
#     else:
#         item.delete()

#     return redirect('cart_view')


# @login_required
# def remove_item(request, item_id):
#     item = get_object_or_404(CartItem, id=item_id)
#     item.delete()
#     return redirect('cart_view')


# @login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()   # ✅ FIXED
    total = cart.total_price()

    return render(request, 'cart/checkout.html', {
        'cart': cart,
        'items': items,
        'total': total
    })


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from products.models import Product
from .models import Cart, CartItem


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )

    if not created:
        cart_item.quantity += 1

    cart_item.save()
    return redirect('cart_view')


@login_required
def cart_view(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    total = cart.total_price()

    return render(request, 'cart/cart.html', {
        'cart': cart,
        'items': items,
        'total': total
    })


@login_required
def increase_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.quantity += 1
    item.save()
    return redirect('cart_view')


@login_required
def decrease_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart_view')


@login_required
def remove_item(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('cart_view')
