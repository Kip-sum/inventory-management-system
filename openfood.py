import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product/"


def get_product(barcode):
    """
    Fetch product information from OpenFoodFacts.
    """

    url = f"{BASE_URL}{barcode}.json"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            return None

        data = response.json()

        if data.get("status") != 1:
            return None

        product = data["product"]

        return {
            "product_name": product.get("product_name", ""),
            "brands": product.get("brands", ""),
            "ingredients_text": product.get(
                "ingredients_text", ""
            ),
        }

    except requests.RequestException:
        return None