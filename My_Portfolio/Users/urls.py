
from django.urls import path
from django.contrib.auth import views as auth_views, logout
from . import views

app_name = 'Users'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/',\
         auth_views.LoginView.as_view(template_name='users/login.html',\
                                      next_page= 'Portfolio:home'),\
         name='login'),
    path('logout/',\
         auth_views.LogoutView.as_view(template_name='users/logout.html',\
                                       next_page='Portfolio:home'),\
         name='logout'),
    path('my_profile/', views.profile_page, name='profile'),
    path('profile/edit_project.html/', views.edit_profile, name='edit_profile'),
]