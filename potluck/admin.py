from django.contrib import admin

# Register your models here.
from .models import Dish, Friend

admin.site.register(Friend)
admin.site.register(Dish)