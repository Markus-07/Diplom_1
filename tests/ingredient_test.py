import pytest

from praktikum.ingredient import Ingredient


class TestIngredient:

    @pytest.mark.parametrize(
        "ingredient_type, name, price",
        [
            ("SAUCE", "hot sauce", 100),
            ("FILLING", "cutlet", 100),
        ],
    )
    def test_ingredient_stores_type(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == ingredient_type

    @pytest.mark.parametrize(
        "ingredient_type, name, price",
        [
            ("SAUCE", "hot sauce", 100),
            ("FILLING", "cutlet", 100),
        ],
    )
    def test_ingredient_stores_name(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize(
        "ingredient_type, name, price",
        [
            ("SAUCE", "hot sauce", 100),
            ("FILLING", "cutlet", 100),
        ],
    )
    def test_ingredient_stores_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_price() == price
