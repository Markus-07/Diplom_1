from praktikum import praktikum


class TestPraktikumMain:

    def test_main_prints_receipt(self, capsys):
        praktikum.main()
        captured = capsys.readouterr()
        expected_receipt = (
            "(==== black bun ====)\n"
            "= sauce sour cream =\n"
            "= filling cutlet =\n"
            "= filling dinosaur =\n"
            "(==== black bun ====)\n"
            "\n"
            "Price: 700"
        )
        assert captured.out == expected_receipt + "\n"
