import requests

BASE_URL = "http://127.0.0.1:5000"


def view_inventory():
    response = requests.get(f"{BASE_URL}/inventory")

    if response.status_code == 200:
        items = response.json()

        if not items:
            print("\nNo inventory items.\n")
            return

        print("\nInventory")
        print("-" * 50)

        for item in items:
            print(f"ID: {item['id']}")
            print(f"Name: {item['name']}")
            print(f"Brand: {item['brand']}")
            print(f"Price: ${item['price']}")
            print(f"Stock: {item['stock']}")
            print("-" * 50)
    else:
        print("Error retrieving inventory.")


def add_item():
    name = input("Name: ")
    brand = input("Brand: ")
    price = float(input("Price: "))
    stock = int(input("Stock: "))

    data = {
        "name": name,
        "brand": brand,
        "price": price,
        "stock": stock
    }

    response = requests.post(f"{BASE_URL}/inventory", json=data)

    if response.status_code == 201:
        print("Item added successfully.")
    else:
        print(response.json())


def update_item():
    item_id = int(input("Item ID: "))

    print("Leave blank to keep current value.")

    name = input("New Name: ")
    brand = input("New Brand: ")
    price = input("New Price: ")
    stock = input("New Stock: ")

    data = {}

    if name:
        data["name"] = name

    if brand:
        data["brand"] = brand

    if price:
        data["price"] = float(price)

    if stock:
        data["stock"] = int(stock)

    response = requests.patch(
        f"{BASE_URL}/inventory/{item_id}",
        json=data
    )

    if response.status_code == 200:
        print("Item updated.")
    else:
        print(response.json())


def delete_item():
    item_id = int(input("Item ID: "))

    response = requests.delete(
        f"{BASE_URL}/inventory/{item_id}"
    )

    print(response.json())


def search_product():
    barcode = input("Barcode: ")

    response = requests.get(
        f"{BASE_URL}/search/{barcode}"
    )

    if response.status_code == 200:
        product = response.json()

        print("\nProduct Found")
        print("--------------------------")
        print("Name:", product["product_name"])
        print("Brand:", product["brands"])
        print("Ingredients:")
        print(product["ingredients_text"])

    else:
        print("Product not found.")


def menu():
    while True:

        print("\nInventory Management")
        print("1. View Inventory")
        print("2. Add Item")
        print("3. Update Item")
        print("4. Delete Item")
        print("5. Search Product")
        print("6. Exit")

        choice = input("Choice: ")

        if choice == "1":
            view_inventory()

        elif choice == "2":
            add_item()

        elif choice == "3":
            update_item()

        elif choice == "4":
            delete_item()

        elif choice == "5":
            search_product()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()