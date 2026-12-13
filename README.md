# Digital Laboratory Inventory Manager

## Project Description

The Digital Laboratory Inventory Manager is a Python-based application designed to manage laboratory equipment, chemicals, and consumables.

It helps educational institutions maintain inventory records, track available stock, issue materials to students and staff, record returns, and identify items that require restocking.

## Features

- Add, update, and delete laboratory items.
- Maintain unique item codes.
- Store supplier and purchase information.
- Track available stock and minimum stock levels.
- Issue laboratory items to students and staff.
- Record partial and complete item returns.
- Track outstanding issued quantities.
- Add new stock to existing inventory.
- Search items by name, code, category, or supplier.
- Identify low-stock items.
- Calculate inventory value.
- View inventory summaries.
- Maintain transaction history.
- Export inventory and transaction records to CSV.

## Technologies Used

- Python
- JSON
- CSV
- Object-Oriented Programming
- File Handling
- DateTime
- UUID
- Input Validation

## Project Structure

```text
Laboratory_Inventory_Manager/
│
├── main.py
├── laboratory_manager.py
├── storage.py
├── validators.py
│
├── data/
│   └── .gitkeep
│
├── exports/
│   └── .gitkeep
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Laboratory_Inventory_Manager.git
```

### Step 2: Open the project directory

```bash
cd Laboratory_Inventory_Manager
```

### Step 3: Create a virtual environment (optional)

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Step 5: Run the application

```bash
python main.py
```

No external Python packages are required.

## Application Workflow

1. Add laboratory items with unique item codes.
2. Enter the item name, category, quantity, supplier, and purchase details.
3. Set a minimum stock level for each item.
4. View the available inventory.
5. Issue materials to students or staff.
6. Record returned materials using the original issue transaction ID.
7. Add new stock when supplies are purchased.
8. Monitor low-stock items.
9. Check outstanding issues and transaction history.
10. Export inventory and transaction reports to CSV.

## Example

**Sample Laboratory Item**

| Field | Value |
|---|---|
| Item Code | CHEM001 |
| Item Name | Sodium Chloride |
| Category | Chemicals |
| Quantity | 50 |
| Unit | Bottles |
| Minimum Stock | 10 |
| Supplier | ABC Scientific |
| Purchase Date | 2026-12-01 |
| Purchase Price | Rs. 120 |

If 5 bottles are issued, the available stock becomes 45 bottles.

If 2 bottles are returned, the available stock becomes 47 bottles.

## Stock Management

- **Available:** Quantity is greater than the minimum stock level.
- **Low Stock:** Quantity is equal to or below the minimum stock level.
- **Outstanding Issue:** Some issued quantity has not yet been returned.

## Data Storage

Application records are stored in:

`data/lab_inventory.json`

Generated inventory reports:

`exports/inventory_report.csv`

Generated transaction reports:

`exports/transaction_history.csv`

Personal inventory records and generated CSV reports are excluded from Git using `.gitignore`.

## Important Notes

- This is a local inventory management application.
- Data is stored in JSON files on the local computer.
- It does not connect to an external supplier or purchasing system.
- Item returns must reference the original issue transaction.
- Inventory value is calculated using available quantity multiplied by purchase price per unit.
- This application does not automatically send low-stock notifications.

## Future Improvements

- Add a Tkinter graphical user interface.
- Integrate a MySQL database.
- Generate PDF inventory reports.
- Add barcode and QR code scanning.
- Add separate administrator and laboratory staff accounts.
- Add department-wise inventory management.
- Add automatic low-stock notifications.
- Add laboratory equipment photographs.
- Develop a Django-based web application.

## Learning Outcomes

This project demonstrates:

- Python classes and objects.
- Modular programming.
- JSON data storage.
- CSV report generation.
- CRUD operations.
- File handling.
- Input validation.
- Searching and filtering.
- Stock management.
- Transaction management.
- Date handling.
- Exception handling.

