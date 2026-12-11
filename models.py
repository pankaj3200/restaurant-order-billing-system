"""Represent menu items, order lines, and itemized orders."""

from dataclasses import dataclass


def money(cents):
    """Format integer cents as euros without floating-point arithmetic."""
    # Convert integer cents to euros without rounding a float.
    euros, remainder = divmod(cents, 100)
    return f"€{euros}.{remainder:02d}"


@dataclass(frozen=True)
class MenuItem:
    """Store a menu item's code, name, and price in cents."""

    code: str
    name: str
    price_cents: int

    @classmethod
    def from_row(cls, row):
        """Build a menu item from a CSV record."""
        code = row["code"].strip().upper()
        name = row["name"].strip()
        price = int(row["price_cents"])
        if not code or not name or price <= 0:
            raise ValueError("Menu items need a code, name, and price.")
        return cls(code, name, price)

    def matches(self, code):
        """Check a code entered by a staff member."""
        return self.code == code.strip().upper()

    def cost_for(self, quantity):
        """Calculate the cost of a positive whole-number quantity."""
        if type(quantity) is not int or quantity < 1:
            raise ValueError("Quantity must be a positive whole number.")
        return self.price_cents * quantity

    def display(self):
        """Format one row of the food menu."""
        return f"{self.code}  {self.name}  {money(self.price_cents)}"


@dataclass(frozen=True)
class OrderLine:
    """Hold a menu item and its quantity on one bill line."""

    item: MenuItem
    quantity: int

    def __post_init__(self):
        """Validate the quantity when the line is created."""
        self.item.cost_for(self.quantity)

    def subtotal(self):
        """Return the line total in cents."""
        return self.item.cost_for(self.quantity)

    def add_quantity(self, quantity):
        """Return a replacement line with an increased quantity."""
        self.item.cost_for(quantity)
        return OrderLine(self.item, self.quantity + quantity)

    def display(self):
        """Format the quantity, unit price, and subtotal."""
        unit = money(self.item.price_cents)
        return (
            f"{self.quantity} x {self.item.name} @ {unit}"
            f" = {money(self.subtotal())}"
        )

    def to_record(self):
        """Capture the item and prices for a saved receipt."""
        return {
            "code": self.item.code,
            "name": self.item.name,
            "quantity": self.quantity,
            "unit_price_cents": self.item.price_cents,
            "subtotal_cents": self.subtotal(),
        }


class Order:
    """Collect items for one order and generate its bill."""

    def __init__(self, number):
        """Start with an order number and no items."""
        self.number = number
        self._lines = {}

    def add_item(self, item, quantity):
       
        
        if item.code in self._lines:
            line = self._lines[item.code].add_quantity(quantity)
        else:
            line = OrderLine(item, quantity)
        self._lines[item.code] = line

    def is_empty(self):
        """Check whether the order has any items."""
        return not self._lines

    def total(self):
        """Sum the bill in cents."""
        return sum(line.subtotal() for line in self._lines.values())

    def bill(self):
        """Generate an itemized bill for display."""
        rows = [f"Order {self.number}"]
        rows.extend(line.display() for line in self._lines.values())
        rows.append(f"Total: {money(self.total())}")
        return "\n".join(rows)

    def to_record(self):
        """Prepare the order and its price breakdown for storage."""
        return {
            "order_number": self.number,
            "items": [line.to_record() for line in self._lines.values()],
            "total_cents": self.total(),
        }
