import pytest

from praktikum.bun import Bun


class TestBun:

    def test_get_name_returns_name(self):
        bun = Bun("Краторная булка N-1", 1255.0)
        assert bun.get_name() == "Краторная булка N-1"

    def test_get_price_returns_price(self):
        bun = Bun("Краторная булка N-1", 1255.0)
        assert bun.get_price() == 1255.0

    @pytest.mark.parametrize(
        "name, price",
        [
            ("Краторная булка N-1", 1255.0),
            ("Флюоресцентная булка R2-D3", 988.0),
            ("", 0.0),
        ],
    )
    def test_bun_stores_values(self, name, price):
        bun = Bun(name, price)
        assert bun.name == name
        assert bun.price == price
