from django.contrib import admin
from .models import (
    Category,
    Product,
    ProductImage,
    Color,
    Size,
    ProductVariant,
    Rating
)

# =========================
# INLINE MODELS
# =========================

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1


class RatingInline(admin.TabularInline):
    model = Rating
    extra = 0
    readonly_fields = ('user', 'stars', 'review', 'created_at')


# =========================
# CATEGORY ADMIN
# =========================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('is_active',)
    search_fields = ('name',)


# =========================
# PRODUCT ADMIN
# =========================
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'price', 'is_available', 'average_rating')
    list_filter = ('category', 'is_available')
    search_fields = ('product_name',)
    prepopulated_fields = {'slug': ('product_name',)}
    inlines = [ProductImageInline, ProductVariantInline, RatingInline]


# =========================
# PRODUCT IMAGE ADMIN
# =========================
@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ('product', 'image')


# =========================
# COLOR ADMIN
# =========================
@admin.register(Color)
class ColorAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


# =========================
# SIZE ADMIN
# =========================
@admin.register(Size)
class SizeAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


# =========================
# PRODUCT VARIANT ADMIN
# =========================
@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    list_display = ('product', 'color', 'size')
    list_filter = ('color', 'size')


# =========================
# RATING ADMIN
# =========================
@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('product', 'user', 'stars', 'created_at')
    list_filter = ('stars',)
    search_fields = ('product__product_name', 'user__username')
    readonly_fields = ('created_at',)
