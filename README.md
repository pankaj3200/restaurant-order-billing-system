# Restaurant Order and Billing System

A Python terminal app for staff at a fictional small takeaway restaurant.
Staff can view the food menu, build an order, display a bill, and save a
completed order as an itemized receipt.

## Installation and execution

Install Python 3.10 or later. The project uses only the standard library.
Extract the ZIP, open a terminal in the `restaurant_billing` folder, and run:

```sh
python main.py
```

Use `python3 main.py` if your system uses `python3` for Python 3.

## Example usage

1. Select **1** to view the food menu.
2. Select **2** to start an order.
3. Select **3**, enter `B01`, and enter quantity `2`.
4. Select **3** again, enter `D01`, and enter quantity `1`.
5. Select **4** to view the bill.

```text
2 x Burger @ €6.50 = €13.00
1 x Soft Drink @ €2.00 = €2.00
Total: €15.00
```

Select **5** to save the receipt in `data/receipts/` and **6** to exit.
Each receipt records the order ID, items, quantities, and amounts in cents.
Completed receipts remain available as JSON files after restarting. The
program handles one active order at a time. Open orders are kept in memory.

## Key features

- Load a sample food menu from CSV and look up items by code.
- Combine repeated additions of the same menu item on a single bill line.
- Calculate item subtotals and the grand total using integer cents.
- Reject unknown item codes, invalid quantities, and empty checkout attempts.
- Save a separate JSON receipt for every completed order.

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Terminal prompts, menu loop, and feedback. |
| `models.py` | `MenuItem`, `OrderLine`, and `Order` classes. |
| `restaurant.py` | `Restaurant` class and order workflow. |
| `storage.py` | CSV menu loading and JSON receipt saving. |
| `data/menu.csv` | Fictional sample food menu with prices in cents. |

## Quick checks

- Add an item with quantity `0` or `two` and check for an error.
- Enter an unknown item code such as `X99` and verify the total is unchanged.
- Try to save a new order before adding any items.
- Save the example order, restart the program, and check that its receipt
  still contains a total of `1500` cents.
