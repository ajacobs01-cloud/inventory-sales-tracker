# inventory-sales-tracker

## Week 2: Created the project charter, established the repository structure, and developed the initial calculation prototype. Successfully tested the prototype and confirmed that it calculates a subtotal of $25.50.

## Week 3 - Product Data and State Trace

Each product contains seven fields: SKU, name, category, unit price, quantity, low-stock threshold, and active status.

Three synthetic products have been created in products.json.

### State Trace

| Action | Quantity Before | Change | Quantity After |
|---|---:|---:|---:|
| Starting inventory | - | - | 24 |
| Restock | 24 | +10 | 34 |
| Sale | 34 | -3 | 31 |

### Expected Inventory Output

MUG-001 | Ceramic Mug | Kitchen | $8.50 | Qty: 31 | Low-stock at: 5 | Active: Yes

### Expected Sales Receipt

SALE | MUG-001 | Ceramic Mug | Qty: 3 | Unit price: $8.50 | Subtotal: $25.50

## Week 4 - Validation Decisions

During Week 4, validation functions were added to prevent invalid product information and transactions from affecting inventory.

The program now checks that SKU, product name, and category fields are not empty. Product prices must be greater than zero, inventory quantities cannot be negative, and transaction quantities must be positive whole numbers.

Duplicate SKUs are rejected so that products cannot accidentally overwrite existing records. Sales are also checked against available inventory before being processed. If a sale requests more items than the store has available, the transaction is rejected without changing the product quantity or sales history.

### Validation Tests

| Test | Expected Result |
|---|---|
| Valid sale | Sale accepted and inventory decreased |
| Duplicate SKU | Product rejected |
| Blank product name | Product rejected |
| Oversell attempt | Sale rejected and inventory unchanged |

**Testing Notes:** Record the actual results after running `tests/test_validation.py`.

## Week 5 - Workflow Decomposition

During Week 5, I broke the main application features into smaller workflows. This will make the program easier to develop, test, and maintain.

### 1. Add Product Workflow

```text
Ask the user for the product SKU, name, category, price, and quantity.
Remove unnecessary spaces and convert the SKU to uppercase.
Check that all required fields contain valid information.
Check whether the SKU already exists.
If the SKU already exists, reject the request.
Otherwise, create the product and add it to the inventory.
Display a confirmation message.
```

### 2. Restock Workflow

```text
Ask the user for a product SKU.
Search for the product in the inventory.
If the product does not exist, display an error.
Ask how many units should be added.
Check that the quantity is a positive whole number.
If the quantity is valid, increase the inventory.
Record the restock transaction.
Display the updated quantity.
```

### 3. Record Sale Workflow

```text
Ask the user for the product SKU.
Search for the product.
If the product does not exist, reject the sale.
Ask how many units the customer wants to purchase.
Check that the quantity is positive.
Check that enough inventory is available.
If inventory is insufficient, reject the sale.
Otherwise, calculate the subtotal.
Decrease the product quantity.
Save the sale in the sales history.
Display the sales receipt.
```

### 4. Inventory Report Workflow

```text
Retrieve all products from the inventory.
Display each product's SKU, name, category, price, and quantity.
Compare each product's quantity to its low-stock threshold.
Identify products that need restocking.
Display the inventory information in a readable format.
```

### Implementation and Testing Order

I plan to develop the application in the following order:

1. Product lookup and product management.
2. Restocking and inventory updates.
3. Sales transactions and receipt calculations.
4. Menu navigation and user input.
5. Inventory and low-stock reports.
6. Sales history and additional reporting.
7. Data storage and loading.

Each feature will be tested individually before being integrated into the larger application.

### Menu Mock-up

```text
================================
    INVENTORY AND SALES TRACKER
================================

1. Product Management
2. Transactions
3. Reports
4. Save Data
5. Load Data
6. Quit

Select an option:
```

The menu will allow users to access the main application features without needing to interact directly with the program's internal functions.

### Week 6: Command-Line Interface

**Objective:** Develop a repeating command-line menu that allows users to interact with the inventory and sales application.

**Implementation:**

Created `src/main.py` to serve as the application's main entry point. The program loads the sample product records from `data/products.json` and stores them in a dictionary organized by SKU.

Implemented the following functions:

- `display_menu()`: Displays the application's available menu options.
- `add_product_prompt()`: Collects product information and adds a product using the existing validation logic.
- `find_product()`: Searches for a product using its SKU.
- `find_product_prompt()`: Displays the information for a selected product.
- `restock_product()`: Increases inventory after validating the restock quantity.
- `record_sale_prompt()`: Records a sale and displays the transaction subtotal.
- `view_inventory()`: Displays the current inventory.
- `main()`: Controls the repeating menu and handles user selections.

**Testing:**

Tested the application by finding an existing product, restocking inventory, recording a sale, viewing the updated inventory, and quitting the program. All tests completed successfully without application errors.

The Ceramic Mug test began with 24 units, increased to 29 after a restock of 5 units, and decreased to 26 after a sale of 3 units. The sale subtotal was $25.50.

**Current limitation:** Inventory changes are currently held in memory during program execution. Permanent saving and loading will be implemented in a future milestone.

**Progress:** Week 6 completed successfully. The application now supports basic inventory and sales operations through a repeating command-line menu.

### Week 7: Search Improvements and User Experience

**Objective:** Improve product searching and make inventory information easier to read.

**Implementation:**

Updated `src/main.py` with a new `search_products()` function that searches product names using partial, case-insensitive matching. The program uses `casefold()` to normalize search terms and product names before comparing them.

Added `search_products_prompt()` to collect search terms from users and display matching products.

Updated the command-line menu to include separate options for searching by SKU and searching by product name.

Improved the inventory report by displaying product details in a more readable format, including prices with two decimal places and low-stock warnings when inventory reaches or falls below its threshold.

**Testing:**

Successfully tested:
- Lowercase product-name searches.
- Uppercase product-name searches.
- Partial product-name searches.
- Searches with no matching results.
- Blank search input.
- Inventory report formatting and low-stock warnings.

All tests passed successfully.

**Progress:** Week 7 completed successfully. Product searching and inventory display are now more user-friendly.

### Week 8: Reports and Product Management

**Objective:** Expand the inventory application with product management features and additional reporting capabilities.

**Implementation:**

Updated `src/main.py` to support additional inventory and sales management functions.

Implemented the following features:

- **Product Updates:** Added `update_product_prompt()` to allow users to update an existing product's name, category, unit price, and low-stock threshold. Existing values are retained when the user presses Enter. New values are validated before changes are applied.
- **Low-Stock Report:** Added `low_stock_report()` to identify products whose inventory quantities are at or below their configured low-stock thresholds.
- **Sales History:** Added `sales_history_report()` to display completed sales in chronological order, including product information, quantities, subtotals, and total revenue.
- **Menu Improvements:** Expanded the command-line menu to include options for viewing low-stock reports, viewing sales history, and updating products.

The application continues to use a dictionary keyed by SKU to manage products and a list of dictionaries to maintain sales transactions.

**Testing:**

Successfully tested the application using five products and three sales transactions.

Testing included:
- Adding two new products.
- Recording three sales transactions.
- Confirming that sales subtotals were calculated correctly.
- Verifying that the low-stock report identified products at or below their thresholds.
- Confirming that sales history displayed transactions in chronological order.
- Updating an existing product while retaining fields that were left unchanged.

All tests completed successfully.

**Current limitation:** Product updates, inventory changes, and sales transactions are currently stored in memory during execution. Permanent JSON storage will be implemented in a later milestone.

**Progress:** Week 8 completed successfully. The application now includes expanded product management, inventory reporting, low-stock monitoring, and sales history reporting.

### Week 9: Object-Oriented Programming and the Product Class

**Objective:** Introduce object-oriented programming by creating a Product class that manages product information and inventory operations.

**Implementation:**

Created `src/models.py` containing a `Product` class. The class stores product attributes and manages inventory through its own methods.

Implemented the following attributes:
- SKU
- Product name
- Category
- Unit price
- Inventory quantity
- Low-stock threshold
- Active status

Implemented the following methods:
- `__init__()`: Initializes a product and validates its information.
- `restock()`: Increases inventory while enforcing positive quantity requirements.
- `sell()`: Validates a sale, checks available inventory, calculates the subtotal, and decreases inventory.
- `is_low_stock()`: Determines whether inventory is at or below the low-stock threshold.
- `to_dict()`: Converts a Product object into a dictionary for future JSON storage.

Updated `src/main.py` to use Product objects instead of product dictionaries. The application now calls the Product class methods to perform restocking, sales, and low-stock checks.

**Testing:**

Created `tests/test_product.py` with eight automated tests covering:
- Valid product creation.
- Rejection of negative starting inventory.
- Successful restocking.
- Rejection of invalid restock quantities.
- Successful sales.
- Rejection of overselling without changing inventory.
- Low-stock detection.
- Rejection of zero-quantity sales.

All eight Product tests passed. Existing validation tests also passed, and the application was manually tested to confirm that its menu and inventory operations continued to function correctly.

**Progress:** Week 9 completed successfully. Product information and inventory business rules are now organized within a dedicated Product class, improving code organization and maintainability.

#### Product Class UML Diagram

The following diagram illustrates the structure of the Product class, including its attributes and methods.

```text
+--------------------------------------+
|                Product               |
+--------------------------------------+
| - sku: str                            |
| - name: str                           |
| - category: str                       |
| - unit_price: float                   |
| - quantity: int                       |
| - low_stock_threshold: int            |
| - active: bool                        |
+--------------------------------------+
| + __init__()                          |
| + restock(amount): int                |
| + sell(amount): dict                  |
| + is_low_stock(): bool                |
| + to_dict(): dict                     |
+--------------------------------------+
```

The Product class encapsulates product information and inventory operations. Its methods enforce business rules so that invalid restocking and sales operations are rejected before inventory is changed.

### Week 10: Exception Handling and Automated Testing

**Objective:** Improve application reliability through specific exception handling and expanded automated testing.

**Exception Handling Improvements**

- Added specific exception handling to the sales workflow.
- Used `ValueError` to handle invalid quantities and insufficient inventory.
- Used `KeyError` to handle product SKUs that do not exist.
- Avoided bare exception handling so unexpected errors are not hidden.
- Added a `complete_sale()` function to separate the sales process from user prompts.
- Ensured a transaction is added to sales history only after the product successfully processes the sale.

**Automated Testing**

Created `tests/test_inventory_workflow.py` to test the complete sales workflow.

The tests verify:
- Successful sales update inventory and sales history.
- Overselling is rejected without changing inventory.
- Failed sales do not appear in sales history.
- Zero-quantity sales are rejected.
- Missing product SKUs are handled correctly.
- Lowercase SKUs are normalized and accepted.

Existing Week 9 Product class tests were retained.

**Testing Results**

Ran the automated test suite using:

```bash
python -m unittest discover -s tests -v
```

All tests passed successfully. Manual testing also confirmed that successful sales work correctly and invalid sales do not crash the application or incorrectly change inventory or sales history.

**Week 10 Completion**

The application now has improved exception handling and stronger safeguards against invalid transactions. Automated tests verify that failed operations do not leave inventory or sales records in an inconsistent state.

### Week 11: Modular Programming and Integration

**Objective:** Organize the Inventory and Sales Tracker into separate Python modules to improve code organization, readability, and maintainability.

**Module Organization**

The application was divided into the following modules:

- **models.py:** Contains the Product class, including product information, inventory methods, validation, and dictionary conversion.
- **inventory.py:** Handles product operations, including adding products, finding products, searching by name, restocking, recording sales, and updating product information.
- **reports.py:** Generates inventory reports, low-stock reports, and sales history reports.
- **storage.py:** Handles loading product information from JSON files and provides a function for saving product data.
- **main.py:** Serves as the main application entry point. It displays the menu, collects user input, and connects the other modules.
- **validation.py:** Contains reusable validation functions for product information, prices, and quantities.

**Integration Improvements**

- Reorganized the application by moving functions into their appropriate modules.
- Updated imports so modules can communicate with one another.
- Kept user prompts and menu navigation in `main.py`.
- Moved product operations into `inventory.py`.
- Moved reporting functions into `reports.py`.
- Moved JSON loading and saving functionality into `storage.py`.
- Updated the inventory workflow test to import `complete_sale()` from `inventory.py` instead of `main.py`.
- Preserved existing product functionality and automated tests.

**Testing Results**

Ran the automated test suite using:

```bash
python -m unittest discover -s tests -v
```

The application was also manually tested to verify that product management, searching, restocking, sales, inventory reports, low-stock reports, and sales history continued working after the modular reorganization.

**Week 11 Completion**

The application is now organized into separate modules with clearly defined responsibilities. This structure makes future improvements easier and prepares the project for more reliable data persistence in Week 12.

### Week 12 – JSON Data Persistence

**Goal:** Add JSON file storage so product information and inventory quantities remain available after the program closes.

**Work Completed:**
- Updated `storage.py` to load product information from `data/products.json`.
- Added safe handling for missing data files so the application can start with an empty inventory.
- Added validation when loading JSON data to prevent invalid product records from being loaded.
- Added error handling for malformed JSON and invalid product data.
- Updated the application to save product information after successful additions, restocking, sales, and product updates.
- Added a save operation when the user exits the application.
- Used a temporary file when saving to help protect the existing data file from incomplete writes.
- Created automated tests for saving, reloading, missing files, and malformed or invalid JSON data.

**Testing Notes:**
- All automated tests passed.
- Verified that inventory changes were saved to `products.json`.
- Restarted the application and confirmed that previously saved inventory quantities were still present.
- Confirmed that missing or invalid JSON data does not overwrite an existing in-memory inventory.

**Result:** Product information and inventory quantities now persist between application sessions through JSON storage.

### Week 13 – Transaction Inheritance and Polymorphism

**Goal:** Introduce object-oriented transaction tracking using inheritance and polymorphism.

**Work Completed:**
- Created a base `Transaction` class containing shared transaction information.
- Created `Sale` and `Restock` subclasses that inherit from `Transaction`.
- Added automatically generated transaction IDs and timestamps.
- Implemented method overriding to identify different transaction types.
- Updated `inventory.py` to create transaction objects when products are sold or restocked.
- Updated `main.py` to maintain a shared transaction history.
- Updated `reports.py` to display transaction objects and their information.
- Updated the sale and restock prompts to display transaction details and receipts.

**Testing Notes:**
- Automated tests passed after integrating the transaction classes.
- Verified that successful sales decrease inventory.
- Verified that successful restocking increases inventory.
- Confirmed that both transaction types appear in transaction history.
- Verified that transaction IDs, quantities, subtotals, and timestamps display correctly.

**Result:** The application now uses inheritance and polymorphism to represent, track, and report sales and restocking transactions.

### Week 14 – Recursion and Reliability Testing

**Goal:** Introduce recursion and improve the application's ability to handle invalid inputs and unexpected data.

**Work Completed:**
- Created `recursion.py` with a recursive helper function to calculate total inventory quantities.
- Implemented a base case for an empty product list.
- Implemented a recursive case that adds the current product quantity to the remaining products.
- Created automated tests for multiple products, empty lists, single products, and products with zero inventory.
- Added reliability tests for negative and zero restock quantities.
- Added reliability tests for negative and zero sale quantities.
- Tested invalid product updates to ensure failed updates do not partially modify product information.
- Verified that rejected transactions do not change inventory or transaction history.
- Retained JSON storage tests for missing files, malformed JSON, and invalid product records.

**Testing Notes:**
- All automated tests passed.
- Verified recursive inventory calculations.
- Confirmed invalid transactions are rejected.
- Confirmed unsuccessful product updates leave existing information unchanged.
- Confirmed invalid JSON data does not replace existing in-memory inventory.

**Result:** The application now includes a recursive inventory calculation and stronger validation to protect inventory data from invalid operations.

### Week 15 – Final Reports and Project Preparation

This week focused on improving the application's reporting capabilities and preparing the project for final submission.

**Completed work:**
- Added a Sales Summary Report to provide an overview of sales performance.
- Calculated total revenue and total units sold using recorded sale transactions.
- Added sales breakdowns by individual product and product category.
- Added a best-selling product section based on the number of units sold.
- Included alphabetical SKU ordering to resolve ties between best-selling products.
- Updated the main menu to include the Sales Summary Report as option 10 while keeping Quit as option 11.
- Created automated tests to verify revenue calculations, units sold, best-selling products, and the handling of restock transactions.
- Performed manual testing to confirm that the reports and application functions work as expected.

**Testing:**
The automated test suite passed. Manual testing also confirmed that the Sales Summary Report displays the correct information and that inventory changes are saved correctly.

**Project status:**
The application's primary inventory, sales, transaction, storage, and reporting features are implemented. Final documentation and project preparation remain.
