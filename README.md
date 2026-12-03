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
