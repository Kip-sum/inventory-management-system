# Inventory Management System

## Description

A Flask REST API for managing inventory items.

Features include:

- View inventory
- Add inventory items
- Update inventory
- Delete inventory
- Search OpenFoodFacts by barcode
- CLI interface
- Unit testing with python -m pytest

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run Flask

```bash
python app.py
```

Server runs on

```
http://127.0.0.1:5000
```

---

## Run CLI

```bash
python cli.py
```

---

## Run Tests

```bash
python -m pytest
```

---

## API Endpoints

### GET

```
/inventory
```

Returns all inventory.

### GET

```
/inventory/<id>
```

Returns one item.

### POST

```
/inventory
```

Creates a new inventory item.

Example JSON

```json
{
  "name": "Milk",
  "brand": "Silk",
  "price": 5.99,
  "stock": 15
}
```

### PATCH

```
/inventory/<id>
```

Updates an inventory item.

### DELETE

```
/inventory/<id>
```

Deletes an inventory item.

### Search OpenFoodFacts

```
/search/<barcode>
```

