# cart/context_processors.py
from django.db.models import Sum
from .models import CartItem

def cart_count(request):
    if request.user.is_authenticated:
        total_qty = CartItem.objects.filter(cart__user=request.user).aggregate(total=Sum('quantity'))['total']
        return {'cart_count': total_qty or 0}
    return {'cart_count': 0}
