# Sales dataset — data dictionary

**Grain:** one row per order (240 synthetic rows, January 2024–December 2025).

| Column | Type | Definition |
|---|---|---|
| order_id | Text | Unique synthetic order identifier |
| order_date | Date | Order creation date |
| region | Text | Sales region: North, South, East or West |
| category | Text | Product category |
| product | Text | Product name |
| quantity | Whole number | Units sold on the order |
| unit_price | Decimal | Selling price per unit (₹, synthetic) |
| unit_cost | Decimal | Cost per unit (₹, synthetic) |

## Measures
- Net sales = quantity × unit price, summed across orders.
- Gross profit = quantity × (unit price − unit cost), summed across orders.
- Gross margin % = gross profit ÷ net sales.
- AOV = net sales ÷ distinct order count.

All records and values are synthetic and are not actual company sales.
