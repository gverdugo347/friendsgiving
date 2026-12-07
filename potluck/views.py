from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.http import HttpResponse
from openpyxl import Workbook
# Create your views here.

from .forms import DishForm
from .models import Dish

def dashboard(request):
    dishes = Dish.objects.all()
    rows = (
        Dish.objects
        .values("category")
        .annotate(count=Count("id"))
        .order_by("category")

    )

    chart_data = {
        "category_labels": [row["category"] for row in rows],
        "category_counts": [row["count"] for row in rows],
        "dish_names": [dish.name for dish in dishes],
        "prep_minutes": [dish.prep_minutes for dish in dishes],


    }

    return render(request, "dashboard.html", {"dishes": dishes, "chart_data": chart_data})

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

def export_xlsx(request):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Dishes"

    sheet.append(["Dish", "Brought by", "Category", "Prep minutes", "Servings", "Allergens"])
    for dish in Dish.objects.all():
        sheet.append([dish.name, dish.friend.name, dish.category, dish.prep_minutes, dish.servings, dish.allergens])
    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = 'attachment; filename="friendsgiving.xlsx"'        
    workbook.save(response)
    return response