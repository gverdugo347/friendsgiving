from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name = "dashboard"),
    path("dishes/new/", views.dish_create, name ="dish_create"),
    path("dishes/<int:dish_id>/edit/", views.dish_update, name = "dish_update"),
    path("dishes/<int:dish_id>/delete/", views.dish_delete, name = "dish_delete"),
    path("export/", views.export_xlsx, name="export_xlsx"),
]