from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q, Avg
from django.contrib.auth.decorators import login_required

from .models import (
    Product,
    Category,
    ProductVariant,
    Rating
)


# =========================
# PRODUCT LIST
# =========================
def product_list(request):
    products = Product.objects.filter(is_available=True)
    categories = Category.objects.filter(is_active=True)

    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories
    })


# =========================
# PRODUCT DETAIL
# =========================
def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)

    images = product.images.all()
    variants = product.variants.select_related('color', 'size')
    ratings = product.ratings.select_related('user')
    average_rating = ratings.aggregate(avg=Avg('stars'))['avg']

    # User rating check
    user_rating = None
    if request.user.is_authenticated:
        user_rating = ratings.filter(user=request.user).first()

    return render(request, 'products/product_detail.html', {
        'product': product,
        'images': images,
        'variants': variants,
        'ratings': ratings,
        'average_rating': round(average_rating, 1) if average_rating else 0,
        'user_rating': user_rating
    })


# =========================
# CATEGORY PRODUCTS
# =========================
def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug, is_active=True)
    products = Product.objects.filter(category=category, is_available=True)
    return render(request, 'products/product_list.html', {
        'category': category,
        'products': products
    })



# =========================
# SEARCH PRODUCTS
# =========================
def search_products(request):
    query = request.GET.get('q')
    products = []

    if query:
        products = Product.objects.filter(
            Q(product_name__icontains=query) |
            Q(description__icontains=query),
            is_available=True
        )

    return render(request, 'products/search_results.html', {
        'products': products,
        'query': query
    })


# =========================
# ADD / UPDATE PRODUCT RATING
# =========================
@login_required
def add_rating(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_available=True)

    if request.method == 'POST':
        stars = int(request.POST.get('stars'))
        review = request.POST.get('review', '')

        Rating.objects.update_or_create(
            product=product,
            user=request.user,
            defaults={
                'stars': stars,
                'review': review
            }
        )

    return redirect('product_detail', slug=product.slug)
