# from django.urls import path
# from . import views

# urlpatterns = [
#     path('product_list/', views.product_list, name='product_list'),
#     path('category/<slug:slug>/', views.category_product, name='category_product'),
#     path('search/', views.search_products, name='search_products'),
#     path('<slug:slug>/', views.product_detail, name='product_detail'),
# ]


# urlpatterns = [
#     path('product_list/', views.product_list, name='product_list'),
#     path('product/', views.product_detail, name='product_detail'),
#     path('category/', views.category_products, name='category_products'),

#     path('search/', views.search_products, name='search_products'),
#     path('rate/<int:product_id>/', views.add_rating, name='add_rating'),
   

# ]

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.product_list, name='product_list'),
#     path('<slug:slug>/', views.product_detail, name='product_detail'),
#     path('category/<slug:slug>/', views.category_products, name='category_products'),
#     path('search/', views.search_products, name='search_products'),
#     path('rate/<int:product_id>/', views.add_rating, name='add_rating'),
# ]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),

    # 🔹 STATIC routes FIRST
    path('search/', views.search_products, name='search_products'),
    path('category/<slug:slug>/', views.category_products, name='category_products'),
    path('rate/<int:product_id>/', views.add_rating, name='add_rating'),

    # 🔹 DYNAMIC slug LAST
    path('<slug:slug>/', views.product_detail, name='product_detail'),
]
