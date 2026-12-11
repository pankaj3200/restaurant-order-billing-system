"""Run the Restaurant Order and Billing System in a terminal."""

import csv
from pathlib import Path

from restaurant import Restaurant
from storage import load_menu

DATA = Path(__file__).resolve().parent / "data"

OPTIONS = """
1. View food menu
2. Start a new order
3. Add an item to the current order
4. View the itemized bill
5. Finalize and save the order
6. Exit
"""


def read_quantity():
    """Prompt for a quantity and report non-integer input clearly."""
    try:
        return int(input("Quantity: "))
    except ValueError as error:
        raise ValueError(
            "Quantity must be a positive whole number."
        ) from error


def run_menu(restaurant):
    """Repeat the menu until the staff member chooses to exit."""
    while True:
        print(OPTIONS)
        choice = input("Enter your choice: ").strip()
        try:
            if choice == "1":
                print(restaurant.view_menu())
            elif choice == "2":
                print(f"Started order {restaurant.start_order()}.")
            elif choice == "3":
                code = input("Item code: ")
                restaurant.add_item(code, read_quantity())
                print("Item added.")
            elif choice == "4":
                print(restaurant.view_bill())
            elif choice == "5":
                print(f"Saved receipt: {restaurant.finalize_order()}")
            elif choice == "6":
                if restaurant.current_order is not None:
                    answer = input("Discard the unsaved order? [y/N] ")
                    if answer.strip().lower() != "y":
                        continue
                return
            else:
                print("Choose a number from 1 to 6.")
        except ValueError as error:
            print(f"Error: {error}")
        except OSError as error:
            print(f"Could not save the receipt: {error}")


def main():
    """Load the sample menu and start the interface."""
    try:
        menu = load_menu(DATA / "menu.csv")
    except (OSError, ValueError, csv.Error) as error:
        print(f"Could not load the food menu: {error}")
        return 1
    print("Restaurant Order and Billing System")
    try:
        run_menu(Restaurant(menu, DATA / "receipts"))
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended. Any open order was discarded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
