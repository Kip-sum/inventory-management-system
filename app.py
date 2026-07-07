from flask import Flask, jsonify, request

from inventory import (
    inventory,
    get_all_items,
    get_item,
    add_item,
    delete_item,
    next_id
)

from models import InventoryItem
from openfood import get_product

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Inventory Management API"
    })


@app.route("/inventory", methods=["GET"])
def all_inventory():
    return jsonify(
        [item.to_dict() for item in get_all_items()]
    )


@app.route("/inventory/<int:item_id>", methods=["GET"])
def single_item(item_id):
    item = get_item(item_id)

    if not item:
        return jsonify({
            "error": "Item not found"
        }), 404

    return jsonify(item.to_dict())


@app.route("/inventory", methods=["POST"])
def create_item():
    data = request.json

    if not data:
        return jsonify({
            "error": "Missing JSON"
        }), 400

    required = ["name", "brand", "price", "stock"]

    for field in required:
        if field not in data:
            return jsonify({
                "error": f"{field} required"
            }), 400

    item = InventoryItem(
        next_id(),
        data["name"],
        data["brand"],
        data["price"],
        data["stock"]
    )

    add_item(item)

    return jsonify(item.to_dict()), 201


@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    item = get_item(item_id)

    if not item:
        return jsonify({
            "error": "Item not found"
        }), 404

    item.update(request.json)

    return jsonify(item.to_dict())


@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def remove_item(item_id):
    success = delete_item(item_id)

    if not success:
        return jsonify({
            "error": "Item not found"
        }), 404

    return jsonify({
        "message": "Item deleted"
    })


@app.route("/search/<barcode>", methods=["GET"])
def search_product(barcode):
    product = get_product(barcode)

    if product is None:
        return jsonify({
            "error": "Product not found"
        }), 404

    return jsonify(product)


if __name__ == "__main__":
    app.run(debug=True)