from django.shortcuts import render

from .models import FoodOrder


def home(request):
    orders = FoodOrder.objects.all()
    return render(request, "index.html", {"orders": orders})
