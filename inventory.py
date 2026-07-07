from models import InventoryItem

inventory = [
    InventoryItem(
        1,
        "Organic Almond Milk",
        "Silk",
        4.99,
        20
    ),
    InventoryItem(
        2,
        "Whole Wheat Bread",
        "Nature's Own",
        2.50,
        35
    ),
    InventoryItem(
        3,
        "Peanut Butter",
        "Skippy",
        5.99,
        18
    )
]


def get_all_items():
    return inventory


def get_item(item_id):
    for item in inventory:
        if item.id == item_id:
            return item
    return None


def add_item(item):
    inventory.append(item)


def delete_item(item_id):
    item = get_item(item_id)

    if item:
        inventory.remove(item)
        return True

    return False


def next_id():
    if len(inventory) == 0:
        return 1

    return max(item.id for item in inventory) + 1