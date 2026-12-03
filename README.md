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
