from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def create_order(request):
    return HttpResponse("Yangi buyurtma")

def order_detail(request):
    return HttpResponse("Buyurtma holatini korish")

def cancel_order(request):
    return HttpResponse("buyurtmani bekor qilish")



