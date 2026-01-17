# from django.urls import path
# from .views import review_list, add_review, edit_review, delete_review

# urlpatterns = [
#     path('review_list/', review_list, name='review_list'),
#     path('add/<int:order_id>/', add_review, name='add_review'),
#     path('edit/<int:id>/', edit_review, name='edit_review'),
#     path('delete/<int:id>/', delete_review, name='delete_review'),
# ]


from django.urls import path
from . import views

urlpatterns = [
    path('add/<int:order_id>/', views.add_review, name='add_review'),
]
