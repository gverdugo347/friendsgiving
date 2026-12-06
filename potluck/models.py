from django.db import models

# Create your models here.
class Friend(models.Model):
    name = models.CharField(max_length = 100)

    def __str__(self):
        return self.name
    
class Dish(models.Model):
    CATEGORY_CHOICES = [
        ("appetizer", "Appetizer"),
        ("main", "Main"),
        ("side", "Side"),
        ("dessert", "Dessert"),
        ("drink", "Drink"),
    ]

    friend = models. ForeignKey(Friend, on_delete = models.CASCADE)
    name = models.CharField(max_length = 100)
    category = models.CharField(max_length = 20, choices = CATEGORY_CHOICES)
    prep_minutes = models.IntegerField()
    servings = models.IntegerField()
    allergens = models.CharField(max_length = 200, blank = True)
    date_added = models.DateField(auto_now_add=True)

def __str__(self):
    return f"{self.name} ({self.friend.name})"