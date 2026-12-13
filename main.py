from laboratory_manager import LaboratoryManager


manager = LaboratoryManager()


def line():
    print("-" * 65)


def show_menu():
    line()
    print("       DIGITAL LABORATORY INVENTORY MANAGER")
    line()
    print("1.  Add Laboratory Item")
    print("2.  View All Inventory")
    print("3.  Search Inventory")
    print("4.  Update Item Details")
    print("5.  Delete Item")
    print("6.  Issue Item")
    print("7.  Return Issued Item")
    print("8.  Add Stock")
    print("9.  View Low Stock Items")
    print("10. View Outstanding Issues")
    print("11. View Transaction History")
    print("12. Inventory Summary")
    print("13. Export Inventory to CSV")
    print("14. Export Transactions to CSV")
    print("0.  Exit")
    line()


def add_item():
    print("\nADD LABORATORY ITEM")

    item = manager.add_item(
        input("Item Code: "),
        input("Item Name: "),
        input("Category: "),
        input("Available Quantity: "),
        input("Unit (pieces, bottles, packets): "),
        input("Minimum Stock Level: "),
        input("Supplier: "),
        input("Purchase Date (YYYY-MM-DD): "),
        input("Purchase Price Per Unit: ")
    )

    print(f"\nItem '{item['name']}' added successfully.")


def view_inventory(items=None):
    items = manager.data["items"] if items is None else items

    print("\nLABORATORY INVENTORY")
    line()

    if not items:
        print("No inventory records found.")
        return

    for item in items:
        print(f"Code: {item['item_code']}")
        print(f"Name: {item['name']}")
        print(f"Category: {item['category']}")
        print(f"Quantity: {item['quantity']} {item['unit']}")
        print(f"Minimum Stock: {item['minimum_stock']}")
        print(f"Supplier: {item['supplier']}")
        print(f"Purchase Date: {item['purchase_date']}")
        print(f"Price Per Unit: Rs. {item['purchase_price']:.2f}")

        if item["quantity"] <= item["minimum_stock"]:
            print("Stock Status: LOW STOCK")
        else:
            print("Stock Status: Available")

        line()


def search_inventory():
    keyword = input("Enter item name, code, category or supplier: ")
    results = manager.search_items(keyword)
    view_inventory(results)


def update_item():
    code = input("Enter Item Code: ")

    print("\nLeave a field blank to keep its existing value.")

    updates = {}

    for field in ["name", "category", "unit", "supplier"]:
        value = input(f"New {field.replace('_', ' ').title()}: ")
        if value.strip():
            updates[field] = value

    minimum = input("New Minimum Stock Level: ")
    if minimum.strip():
        updates["minimum_stock"] = minimum

    price = input("New Purchase Price Per Unit: ")
    if price.strip():
        updates["purchase_price"] = price

    manager.update_item(code, **updates)
    print("Item details updated successfully.")


def delete_item():
    code = input("Enter Item Code to delete: ")

    confirm = input("Are you sure? (yes/no): ").strip().lower()

    if confirm == "yes":
        manager.delete_item(code)
        print("Item deleted successfully.")
    else:
        print("Deletion cancelled.")


def issue_item():
    print("\nISSUE LABORATORY ITEM")

    transaction = manager.issue_item(
        input("Item Code: "),
        input("Student/Staff Name: "),
        input("Quantity to Issue: ")
    )

    print("\nItem issued successfully.")
    print(f"Issue Transaction ID: {transaction['transaction_id']}")


def return_item():
    print("\nRETURN ISSUED ITEM")

    print("\nOutstanding Issues:")
    view_outstanding_issues()

    transaction_id = input("\nEnter Original Issue Transaction ID: ")
    quantity = input("Quantity to Return: ")

    record = manager.return_item(transaction_id, quantity)

    print("\nItem returned successfully.")
    print(f"Return Transaction ID: {record['transaction_id']}")


def add_stock():
    code = input("Enter Item Code: ")
    quantity = input("Quantity to Add: ")

    item = manager.add_stock(code, quantity)

    print(
        f"Stock updated. Available quantity: "
        f"{item['quantity']} {item['unit']}"
    )


def view_low_stock():
    print("\nLOW STOCK ITEMS")
    view_inventory(manager.get_low_stock_items())


def view_outstanding_issues():
    issues = manager.get_outstanding_issues()

    print("\nOUTSTANDING ISSUES")
    line()

    if not issues:
        print("No outstanding issues.")
        return

    for issue in issues:
        pending = issue["quantity"] - issue["returned_quantity"]

        print(f"Transaction ID: {issue['transaction_id']}")
        print(f"Item: {issue['item_name']} ({issue['item_code']})")
        print(f"Issued To: {issue['person']}")
        print(f"Issued Quantity: {issue['quantity']}")
        print(f"Returned Quantity: {issue['returned_quantity']}")
        print(f"Pending Quantity: {pending}")
        print(f"Issue Date: {issue['date']}")
        line()


def view_transactions():
    print("\nTRANSACTION HISTORY")
    line()

    transactions = manager.data["transactions"]

    if not transactions:
        print("No transactions available.")
        return

    for record in transactions:
        print(f"Transaction ID: {record['transaction_id']}")
        print(f"Type: {record['type']}")
        print(f"Item: {record['item_name']} ({record['item_code']})")
        print(f"Person: {record['person']}")
        print(f"Quantity: {record['quantity']}")

        if record["type"] == "ISSUE":
            print(f"Returned: {record['returned_quantity']}")

        if record.get("reference_id"):
            print(f"Reference Issue ID: {record['reference_id']}")

        print(f"Date: {record['date']}")
        line()


def inventory_summary():
    summary = manager.get_summary()

    print("\nINVENTORY SUMMARY")
    line()

    print(f"Total Item Types: {summary['total_item_types']}")
    print(f"Total Available Units: {summary['total_units']}")
    print(f"Low Stock Item Types: {summary['low_stock_items']}")
    print(f"Outstanding Issue Records: {summary['outstanding_issues']}")
    print(f"Inventory Value: Rs. {summary['inventory_value']:.2f}")

    line()


def export_inventory():
    path = manager.export_inventory()
    print(f"Inventory report exported to: {path}")


def export_transactions():
    path = manager.export_transactions()
    print(f"Transaction history exported to: {path}")


def main():
    actions = {
        "1": add_item,
        "2": view_inventory,
        "3": search_inventory,
        "4": update_item,
        "5": delete_item,
        "6": issue_item,
        "7": return_item,
        "8": add_stock,
        "9": view_low_stock,
        "10": view_outstanding_issues,
        "11": view_transactions,
        "12": inventory_summary,
        "13": export_inventory,
        "14": export_transactions
    }

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("\nThank you for using Laboratory Inventory Manager!")
            break

        action = actions.get(choice)

        if action:
            try:
                action()
            except ValueError as error:
                print(f"\nError: {error}")
            except OSError as error:
                print(f"\nFile operation error: {error}")
        else:
            print("Invalid choice. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
