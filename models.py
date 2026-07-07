class InventoryItem:
    """
    Represents an inventory item.
    """

    def __init__(self, item_id, name, brand, price, stock):
        self.id = item_id
        self.name = name
        self.brand = brand
        self.price = price
        self.stock = stock

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "brand": self.brand,
            "price": self.price,
            "stock": self.stock
        }

    def update(self, data):
        if "name" in data:
            self.name = data["name"]

        if "brand" in data:
            self.brand = data["brand"]

        if "price" in data:
            self.price = data["price"]

        if "stock" in data:
            self.stock = data["stock"]