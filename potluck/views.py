from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.

from .forms import DishForm
from .models import Dish

def dashboard(request):
    dishes = Dish.objects.all()
    return render(request, "dashboard.html", {"dishes": dishes})

def dish_create(request):
    if request.method == "POST":
        form = DishForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    
    else:
        form = DishForm()
    return render(request, "dish_form.html", {"form": form})

def dish_update(request, dish_id):
    dish = get_object_or_404(Dish, id=dish_id)
    if request.method == "POST":
        form = DishForm(request.POST, instance = dish)
        if form.is_valid():
            form.save()
            return redirect("dashboard")
    else:
        form = DishForm(instance = dish)
    return render(request, "dish_form.html", {"form": form})

def dish_delete(request, dish_id):
    dish = get_object_or_404(Dish, id = dish_id)
    if request.method == "POST":
        dish.delete()
        return redirect("dashboard")
    return render(request, "dish_delete.html", {"dish": dish})

