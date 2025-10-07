from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def menu_list(request):
    return HttpResponse("Barcha taomlar")

def menu_detail(request):
    return HttpResponse("Taom haqida malumot")

def menu_category(request):
    return HttpResponse("Kategoryalarga qarab filtirlash")
