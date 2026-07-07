from unittest.mock import patch
import cli


@patch("builtins.input", side_effect=["6"])
def test_menu_exit(mock_input):
    cli.menu()