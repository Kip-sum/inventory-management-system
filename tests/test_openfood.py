from unittest.mock import patch
from openfood import get_product


@patch("requests.get")
def test_get_product(mock_get):

    mock_get.return_value.status_code = 200

    mock_get.return_value.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Organic Almond Milk",
            "brands": "Silk",
            "ingredients_text": "Water, Almonds"
        }
    }

    product = get_product("12345")

    assert product["product_name"] == "Organic Almond Milk"
    assert product["brands"] == "Silk"