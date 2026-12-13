from django.test import TestCase
from io import BytesIO
from openpyxl import load_workbook
from .models import Dish, Friend
# Create your tests here.
#These are tests for the potluck app 
#you can run this all with the following: python manage.py test

#this creates a new friend
def create_friend_helper():
    return Friend.objects.create(name = "Meg")


#this creates a new dish
def create_dish_helper():
    friend = create_friend_helper()
    return Dish.objects.create(
        friend = friend,
        name = "Pumpkin pie",
        category="dessert",
        prep_minutes = 90,
        servings = 8,
        allergens ="dairy, gluten",
    )    

class DishTests(TestCase):
    def test_dashboard_loads(self):
        #this tests that the dashboard page works
        response = self.client.get("/")
        assert response. status_code == 200, "Dashboard should load"

    def test_dashboard_shows_dish(self):
        #this tests that the dish shows up on the dashboard
        create_dish_helper()
        response = self.client.get("/")
        assert b"Pumpkin pie" in response.content, "Dashboard should list the dish"

    def test_dashboard_chart_data(self):
        #this tests that the chart data successfull counts dishes per category
        create_dish_helper()
        response = self.client.get("/")
        chart_data = response.context["chart_data"]
        assert chart_data["category_labels"] == ["dessert"], "Should have one category"
        assert chart_data["category_counts"] == [1], "Should count one dessert"
        assert chart_data["prep_minutes"] == [90], "Should list the prep minutes"

    def test_create_dish(self):
        #this tests creating a dish with the form
        friend = create_friend_helper()
        response = self.client.post(
            "/dishes/new/",
            data={
                "friend": friend.id,
                "name": "Mac and cheese",
                "category": "side",
                "prep_minutes": 67,
                "servings": 12,
                "allergens": "dairy",
            },
        )
        assert response.status_code == 302, "Should redirect to the dashboard after saving"
        assert Dish.objects.count() == 1, "One dish should be saved"
        assert Dish.objects.first().name == "Mac and cheese", "Dish name should be saved"

    def test_update_dish(self):
        #this tests updating a dish
        dish = create_dish_helper()
        response = self.client.post(
            f"/dishes/{dish.id}/edit/",
            data={
                "friend": dish.friend.id,
                "name": "Pumpkin pie",
                "category": "dessert",
                "prep_minutes": 90,
                "servings": 12,
                "allergens": "dairy, gluten",
            },
        )

        assert response.status_code == 302, "should redirect to the dashboard after saving"
        dish.refresh_from_db()
        assert dish.servings == 12, "Servings should be updated"

    def test_delete_dish(self):
        #this test deletes a dish
        dish = create_dish_helper()
        response = self.client.post(f"/dishes/{dish.id}/delete/")
        assert response.status_code == 302, "Should redirect to the dashboard after deleting"
        assert Dish.objects.count() == 0, "Dish should be gone!"

    def test_get_nonexistent_dish(self):
        #this tests editing a dish that does not exits
        response = self.client.get("/dishes/99999/edit/")
        assert response.status_code == 404, "Missing dish should return 404"

    def test_export_xlsx(self):
        #this tests that the export downloads an Excel file with the dish in it 
        create_dish_helper()
        response = self.client.get("/export/")
        assert response.status_code == 200, "Export should work"
        assert "attachment" in response ["Content-Disposition"], "Should download as a file"

        workbook = load_workbook(BytesIO(response.content))
        sheet = workbook["Dishes"]
        assert sheet["A1"].value == "Dish", "First column header should be a dish"
        assert sheet["A2"].value == "Pumpkin pie", "First row should be a dish"
        assert sheet["B2"].value == "Meg", "Should show who is bringing it"


