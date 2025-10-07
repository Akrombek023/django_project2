from django.urls import path
from . import views
from .views import dashboard, manage_menu, manage_users

urlpatterns = [
    path('dashboard', dashboard),
    path('manage_menu', manage_menu),
    path('manage_urls', manage_users),

]