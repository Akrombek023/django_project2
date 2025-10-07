from django.urls import path
from . import views
from .views import menu_list, menu_detail, menu_category

urlpatterns = [
    path('menu_list', menu_list),
    path('menu_detail', menu_detail),
    path('menu_category', menu_category),
]