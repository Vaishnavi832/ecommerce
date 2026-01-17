from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from .views import user_logout

urlpatterns=[
    path('register/', views.register_view,name='register'),
    # path('login/',views.login_view,name='login'),
    # path('logout/',views.logout_view,name='logout'),
    path('change-password/',views.change_password, name='change_password'),
    path('profile/',views.profile_view,name='profile'),
    path('edit_profile/',views.update_profile_view,name='edit_profile'),
    path('add_address/',views.add_address,name='add_address'),
     path('login/', auth_views.LoginView.as_view(
        template_name='accounts/login.html'
    ), name='login'),

    # path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('logout/', user_logout, name='logout'),



  


]