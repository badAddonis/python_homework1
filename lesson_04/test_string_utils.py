import pytest
from string_utils import StringUtils


class TestStringUtils:
    """Тесты для класса StringUtils."""

    def setup_method(self):
        self.utils = StringUtils()

    # --- capitalize ---

    @pytest.mark.parametrize("input_str, expected", [
        ("skypro", "Skypro"),
        ("Skypro", "Skypro"),
        ("123", "123"),
        ("04 апреля 2023", "04 апреля 2023"),
    ])
    def test_capitalize_positive(self, input_str, expected):
        assert self.utils.capitalize(input_str) == expected

    def test_capitalize_empty_string(self):
        assert self.utils.capitalize("") == ""

    def test_capitalize_space(self):
        assert self.utils.capitalize(" ") == " "

    def test_capitalize_none(self):
        with pytest.raises(AttributeError):
            self.utils.capitalize(None)

    # --- trim ---

    @pytest.mark.parametrize("input_str, expected", [
        ("   skypro", "skypro"),
        ("skypro", "skypro"),
        ("  04 апреля 2023", "04 апреля 2023"),
    ])
    def test_trim_positive(self, input_str, expected):
        assert self.utils.trim(input_str) == expected

    def test_trim_empty_string(self):
        assert self.utils.trim("") == ""

    def test_trim_space(self):
        assert self.utils.trim(" ") == ""

    def test_trim_multiple_spaces(self):
        assert self.utils.trim("     ") == ""

    def test_trim_none(self):
        with pytest.raises(AttributeError):
            self.utils.trim(None)

    # --- contains ---

    @pytest.mark.parametrize("string, symbol, expected", [
        ("SkyPro", "S", True),
        ("SkyPro", "U", False),
        ("123", "2", True),
        ("04 апреля 2023", "апреля", True),
    ])
    def test_contains_positive(self, string, symbol, expected):
        assert self.utils.contains(string, symbol) is expected

    def test_contains_empty_string(self):
        assert self.utils.contains("", "a") is False

    def test_contains_space(self):
        assert self.utils.contains(" ", " ") is True

    def test_contains_none_string(self):
        with pytest.raises(AttributeError):
            self.utils.contains(None, "a")

    def test_contains_none_symbol(self):
        with pytest.raises(TypeError):
            self.utils.contains("SkyPro", None)

    # --- delete_symbol ---

    @pytest.mark.parametrize("string, symbol, expected", [
        ("SkyPro", "k", "SyPro"),
        ("SkyPro", "Pro", "Sky"),
        ("123", "2", "13"),
        ("04 апреля 2023", "апреля", "04  2023"),
    ])
    def test_delete_symbol_positive(self, string, symbol, expected):
        assert self.utils.delete_symbol(string, symbol) == expected

    def test_delete_symbol_not_found(self):
        assert self.utils.delete_symbol("SkyPro", "Z") == "SkyPro"

    def test_delete_symbol_empty_string(self):
        assert self.utils.delete_symbol("", "a") == ""

    def test_delete_symbol_space(self):
        assert self.utils.delete_symbol(" ", " ") == ""

    def test_delete_symbol_none(self):
        with pytest.raises(AttributeError):
            self.utils.delete_symbol(None, "a")