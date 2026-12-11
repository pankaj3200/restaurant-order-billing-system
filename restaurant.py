"""Coordinate the food menu and the current takeaway order."""

from uuid import uuid4

from models import Order
from storage import save_receipt


class Restaurant:
    """Manage one staff member's active order and receipt folder."""

    def __init__(self, menu, receipt_directory):
        """Keep the loaded menu and the location for completed orders."""
        self.menu = menu
        self.receipt_directory = receipt_directory
        self.current_order = None

    def view_menu(self):
        """Return the food menu as text."""
        return "\n".join(item.display() for item in self.menu.values())

    def start_order(self):
        """Open an order without replacing an active one."""
        if self.current_order is not None:
            raise ValueError("Finalize the current order first.")
        self.current_order = Order(uuid4().hex)
        return self.current_order.number

    def add_item(self, code, quantity):
        """Look up a menu item and add it to the current order."""
        order = self._active_order()
        for item in self.menu.values():
            if item.matches(code):
                order.add_item(item, quantity)
                return
        raise ValueError(f"Unknown menu item: {code}.")

    def view_bill(self):
        """Return the active order's itemized bill."""
        return self._active_order().bill()

    def finalize_order(self):
        """Save a nonempty order and close it after the save succeeds."""
        order = self._active_order()
        if order.is_empty():
            raise ValueError("Add an item before finalizing the order.")
        # Keep the order open if writing the receipt fails.
        receipt = save_receipt(self.receipt_directory, order)
        self.current_order = None
        return receipt

    def _active_order(self):
        """Require an open order for order-specific actions."""
        if self.current_order is None:
            raise ValueError("Start a new order first.")
        return self.current_order
