from unittest.mock import Mock

import pytest

from praktikum.burger import Burger


class TestBurger:

    def test_new_burger_has_no_bun_and_no_ingredients(self):
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns_assigns_bun(self):
        burger = Burger()
        bun = Mock()
        burger.set_buns(bun)
        assert burger.bun is bun

    def test_add_ingredient_appends_ingredient(self):
        burger = Burger()
        ingredient = Mock()
        burger.add_ingredient(ingredient)
        assert burger.ingredients == [ingredient]

    def test_add_two_ingredients_preserves_order(self):
        burger = Burger()
        first, second = Mock(), Mock()
        burger.add_ingredient(first)
        burger.add_ingredient(second)
        assert burger.ingredients == [first, second]

    def test_remove_ingredient_deletes_by_index(self):
        burger = Burger()
        first, second, third = Mock(), Mock(), Mock()
        burger.add_ingredient(first)
        burger.add_ingredient(second)
        burger.add_ingredient(third)
        burger.remove_ingredient(1)
        assert burger.ingredients == [first, third]

    def test_move_ingredient_changes_position(self):
        burger = Burger()
        first, second, third = Mock(), Mock(), Mock()
        burger.add_ingredient(first)
        burger.add_ingredient(second)
        burger.add_ingredient(third)
        burger.move_ingredient(2, 0)
        assert burger.ingredients == [third, first, second]

    @pytest.mark.parametrize(
        "bun_price, ingredient_prices, expected",
        [
            (100.0, [], 200.0),
            (100.0, [50.0], 250.0),
            (1255.0, [15.0, 200.0, 3000.0], 5725.0),
        ],
    )
    def test_get_price_sums_buns_and_ingredients(self, bun_price, ingredient_prices, expected):
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)
        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)
        assert burger.get_price() == expected

    def test_get_receipt_contains_bun_ingredients_and_price(self):
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = "Краторная булка N-1"
        bun.get_price.return_value = 1255.0
        burger.set_buns(bun)
        ingredient = Mock()
        ingredient.get_type.return_value = "SAUCE"
        ingredient.get_name.return_value = "Соус фирменный Space"
        ingredient.get_price.return_value = 80.0
        burger.add_ingredient(ingredient)

        receipt = burger.get_receipt()

        assert receipt.startswith("(==== Краторная булка N-1 ====)")
        assert "= sauce Соус фирменный Space =" in receipt
        assert receipt.count("(==== Краторная булка N-1 ====)") == 2
        assert receipt.endswith("Price: 2590.0")
