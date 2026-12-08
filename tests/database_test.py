from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestDatabase:

    def test_available_buns_returns_all_buns(self):
        database = Database()
        buns = database.available_buns()
        assert [(bun.get_name(), bun.get_price()) for bun in buns] == [
            ("black bun", 100),
            ("white bun", 200),
            ("red bun", 300),
        ]

    def test_available_ingredients_returns_all_ingredients(self):
        database = Database()
        ingredients = database.available_ingredients()
        assert [(item.get_type(), item.get_name(), item.get_price()) for item in ingredients] == [
            (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
            (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
            (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
            (INGREDIENT_TYPE_FILLING, "cutlet", 100),
            (INGREDIENT_TYPE_FILLING, "dinosaur", 200),
            (INGREDIENT_TYPE_FILLING, "sausage", 300),
        ]
