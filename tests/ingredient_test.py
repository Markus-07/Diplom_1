import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestIngredient:

    @pytest.mark.parametrize(
        "ingredient_type, name, price",
        [
            (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
            (INGREDIENT_TYPE_FILLING, "cutlet", 100),
        ],
    )
    def test_ingredient_stores_type_name_and_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert (ingredient.get_type(), ingredient.get_name(), ingredient.get_price()) == (ingredient_type, name, price)
