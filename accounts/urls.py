from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),

    path('signup/', views.sign_up_view, name='sign-up'),  
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot-password/', views.forgot_password_view, name='forgot-password'),
    path('reset-password/<str:token>/', views.reset_password_view, name='reset-password'),
    path('about/', views.about_view, name='about'),
    
]