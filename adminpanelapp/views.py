from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def dashboard(request):
    return HttpResponse("Barcha buyurtmalar statistikasi")

def manage_menu(request):
    return HttpResponse("toaomlarni qoshish/ochirish")

def manage_users(request):
    return HttpResponse("foydalanuvchini boshqarish")
