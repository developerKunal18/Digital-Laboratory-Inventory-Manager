import csv
from pathlib import Path
from datetime import date
from uuid import uuid4

from storage import Storage
from validators import (
    required_text,
    positive_int,
    non_negative_int,
    positive_float,
    valid_date
)


class LaboratoryManager:
    def __init__(self):
        self.storage = Storage()
        self.data = self.storage.load()

    def save(self):
        self.storage.save(self.data)

    def get_item(self, item_code):
        item_code = item_code.strip().upper()

        for item in self.data["items"]:
            if item["item_code"] == item_code:
                return item

        return None

    def add_item(
        self,
        item_code,
        name,
        category,
        quantity,
        unit,
        minimum_stock,
        supplier,
        purchase_date,
        purchase_price
    ):
        item_code = required_text(item_code, "Item code").upper()

        if self.get_item(item_code):
            raise ValueError("This item code already exists.")

        name = required_text(name, "Item name")
        category = required_text(category, "Category")
        unit = required_text(unit, "Unit")
        supplier = required_text(supplier, "Supplier")

        quantity = non_negative_int(quantity)
        minimum_stock = non_negative_int(
            minimum_stock, "Minimum stock"
        )
        purchase_date = valid_date(purchase_date, "Purchase date")
        purchase_price = positive_float(purchase_price, "Purchase price")

        if date.fromisoformat(purchase_date) > date.today():
            raise ValueError("Purchase date cannot be in the future.")

        item = {
            "item_code": item_code,
            "name": name,
            "category": category,
            "quantity": quantity,
            "unit": unit,
            "minimum_stock": minimum_stock,
            "supplier": supplier,
            "purchase_date": purchase_date,
            "purchase_price": purchase_price,
            "created_at": date.today().isoformat()
        }

        self.data["items"].append(item)
        self.save()

        return item

    def update_item(self, item_code, **updates):
        item = self.get_item(item_code)

        if not item:
            raise ValueError("Item not found.")

        allowed_fields = {
            "name", "category", "unit", "supplier"
        }

        for field, value in updates.items():
            if field in allowed_fields:
                item[field] = required_text(value, field.replace("_", " ").title())

        if "minimum_stock" in updates:
            item["minimum_stock"] = non_negative_int(
                updates["minimum_stock"], "Minimum stock"
            )

        if "purchase_price" in updates:
            item["purchase_price"] = positive_float(
                updates["purchase_price"], "Purchase price"
            )

        self.save()
        return item

    def delete_item(self, item_code):
        item = self.get_item(item_code)

        if not item:
            raise ValueError("Item not found.")

        outstanding = sum(
            transaction["quantity"] - transaction["returned_quantity"]
            for transaction in self.data["transactions"]
            if transaction["type"] == "ISSUE"
            and transaction["item_code"] == item["item_code"]
        )

        if outstanding > 0:
            raise ValueError(
                "Cannot delete this item while issued quantities remain unreturned."
            )

        self.data["items"].remove(item)
        self.save()

    def issue_item(self, item_code, person, quantity):
        item = self.get_item(item_code)

        if not item:
            raise ValueError("Item not found.")

        person = required_text(person, "Student or staff name")
        quantity = positive_int(quantity)

        if quantity > item["quantity"]:
            raise ValueError(
                f"Insufficient stock. Available quantity: {item['quantity']}"
            )

        transaction = {
            "transaction_id": str(uuid4())[:8].upper(),
            "type": "ISSUE",
            "item_code": item["item_code"],
            "item_name": item["name"],
            "person": person,
            "quantity": quantity,
            "returned_quantity": 0,
            "date": date.today().isoformat()
        }

        item["quantity"] -= quantity
        self.data["transactions"].append(transaction)
        self.save()

        return transaction

    def return_item(self, transaction_id, quantity):
        transaction = next(
            (
                record for record in self.data["transactions"]
                if record["transaction_id"] == transaction_id.strip().upper()
                and record["type"] == "ISSUE"
            ),
            None
        )

        if not transaction:
            raise ValueError("Issue transaction not found.")

        quantity = positive_int(quantity)

        outstanding = (
            transaction["quantity"] - transaction["returned_quantity"]
        )

        if quantity > outstanding:
            raise ValueError(
                f"Only {outstanding} item(s) are pending return."
            )

        item = self.get_item(transaction["item_code"])

        if not item:
            raise ValueError("The original inventory item no longer exists.")

        transaction["returned_quantity"] += quantity
        item["quantity"] += quantity

        return_record = {
            "transaction_id": str(uuid4())[:8].upper(),
            "type": "RETURN",
            "reference_id": transaction["transaction_id"],
            "item_code": item["item_code"],
            "item_name": item["name"],
            "person": transaction["person"],
            "quantity": quantity,
            "date": date.today().isoformat()
        }

        self.data["transactions"].append(return_record)
        self.save()

        return return_record

    def add_stock(self, item_code, quantity):
        item = self.get_item(item_code)

        if not item:
            raise ValueError("Item not found.")

        quantity = positive_int(quantity)

        item["quantity"] += quantity
        self.data["transactions"].append({
            "transaction_id": str(uuid4())[:8].upper(),
            "type": "STOCK IN",
            "item_code": item["item_code"],
            "item_name": item["name"],
            "person": "Inventory Update",
            "quantity": quantity,
            "date": date.today().isoformat()
        })

        self.save()
        return item

    def search_items(self, keyword):
        keyword = keyword.strip().lower()

        return [
            item for item in self.data["items"]
            if keyword in item["name"].lower()
            or keyword in item["item_code"].lower()
            or keyword in item["category"].lower()
            or keyword in item["supplier"].lower()
        ]

    def get_low_stock_items(self):
        return [
            item for item in self.data["items"]
            if item["quantity"] <= item["minimum_stock"]
        ]

    def get_outstanding_issues(self):
        return [
            transaction for transaction in self.data["transactions"]
            if transaction["type"] == "ISSUE"
            and transaction["returned_quantity"] < transaction["quantity"]
        ]

    def get_inventory_value(self):
        return round(
            sum(
                item["quantity"] * item["purchase_price"]
                for item in self.data["items"]
            ),
            2
        )

    def get_summary(self):
        items = self.data["items"]

        return {
            "total_item_types": len(items),
            "total_units": sum(item["quantity"] for item in items),
            "low_stock_items": len(self.get_low_stock_items()),
            "outstanding_issues": len(self.get_outstanding_issues()),
            "inventory_value": self.get_inventory_value()
        }

    def export_inventory(self):
        export_dir = Path(__file__).parent / "exports"
        export_dir.mkdir(exist_ok=True)

        file_path = export_dir / "inventory_report.csv"

        fields = [
            "item_code", "name", "category", "quantity",
            "unit", "minimum_stock", "supplier",
            "purchase_date", "purchase_price"
        ]

        with file_path.open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for item in self.data["items"]:
                writer.writerow({
                    field: item.get(field, "")
                    for field in fields
                })

        return file_path

    def export_transactions(self):
        export_dir = Path(__file__).parent / "exports"
        export_dir.mkdir(exist_ok=True)

        file_path = export_dir / "transaction_history.csv"

        fields = [
            "transaction_id", "type", "reference_id",
            "item_code", "item_name", "person",
            "quantity", "returned_quantity", "date"
        ]

        with file_path.open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for transaction in self.data["transactions"]:
                writer.writerow({
                    field: transaction.get(field, "")
                    for field in fields
                })

        return file_path
