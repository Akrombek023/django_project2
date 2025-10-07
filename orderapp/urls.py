from django.urls import path
from . import views
from .views import create_order, order_detail, cancel_order

urlpatterns = [
    path('create_order', create_order),
    path('order_detail', order_detail),
    path('cancel_order', cancel_order)
]