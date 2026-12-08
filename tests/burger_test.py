import pytest
from unittest.mock import MagicMock

from praktikum.burger import Burger


def test_new_burger_has_no_bun():
    burger = Burger()
    assert burger.bun is None


def test_new_burger_has_no_ingredients():
    burger = Burger()
    assert burger.ingredients == []



def test_set_buns():
    bun = MagicMock(name="bun")
    burger = Burger()
    burger.set_buns(bun)
    assert burger.bun is bun


def test_add_ingredient():
    ingredient = MagicMock(name="ingredient")
    burger = Burger()
    burger.add_ingredient(ingredient)
    assert burger.ingredients == [ingredient]


def test_remove_ingredient():
    ingredient = MagicMock(name="ingredient")
    burger = Burger()
    burger.add_ingredient(ingredient)
    burger.remove_ingredient(0)
    assert burger.ingredients == []


def test_move_ingredient():
    first = MagicMock(name="first")
    second = MagicMock(name="second")
    burger = Burger()
    burger.add_ingredient(first)
    burger.add_ingredient(second)

    burger.move_ingredient(1, 0)

    assert burger.ingredients == [second, first]


@pytest.mark.parametrize(
    "bun_price, sauce_price, filling_price",
    [
        (100, 50, 200),
        (300, 0, 0),
        (2599, 90, 1255),
    ],
)
def test_get_price_sums_bun_twice_and_ingredients(bun_price, sauce_price, filling_price):
    bun = MagicMock()
    bun.get_price.return_value = bun_price
    sauce = MagicMock()
    sauce.get_price.return_value = sauce_price
    filling = MagicMock()
    filling.get_price.return_value = filling_price

    burger = Burger()
    burger.set_buns(bun)
    burger.add_ingredient(sauce)
    burger.add_ingredient(filling)

    assert burger.get_price() == bun_price * 2 + sauce_price + filling_price



def test_get_receipt_prints_full_order():
    bun = MagicMock()
    bun.get_name.return_value = "Краторная булка N-200i"
    bun.get_price.return_value = 500
    sauce = MagicMock()
    sauce.get_name.return_value = "Соус Spicy-X"
    sauce.get_type.return_value = "SAUCE"
    sauce.get_price.return_value = 90
    filling = MagicMock()
    filling.get_name.return_value = "Говяжий метеорит"
    filling.get_type.return_value = "FILLING"
    filling.get_price.return_value = 100


    burger = Burger()
    burger.set_buns(bun)
    burger.add_ingredient(sauce)
    burger.add_ingredient(filling)

    expected = (
        "(==== Краторная булка N-200i ====)\n"
        "= sauce Соус Spicy-X =\n"
        "= filling Говяжий метеорит =\n"
        "(==== Краторная булка N-200i ====)\n"
        "\n"
        "Price: 1190"
    )
    assert burger.get_receipt() == expected

