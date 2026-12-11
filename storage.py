"""Read the menu and write completed order receipts."""

import csv
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from models import MenuItem


def load_menu(path):
    """Load a nonempty CSV menu with unique codes."""
    menu = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        if reader.fieldnames != ["code", "name", "price_cents"]:
            raise ValueError("Expected menu columns: code,name,price_cents.")
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"Invalid menu row {reader.line_num}.")
            try:
                item = MenuItem.from_row(row)
            except ValueError as error:
                raise ValueError(
                    f"Invalid menu row {reader.line_num}: {error}"
                ) from error
            if item.code in menu:
                raise ValueError(f"Duplicate menu code: {item.code}.")
            menu[item.code] = item
    if not menu:
        raise ValueError("The food menu is empty.")
    return menu


def save_receipt(directory, order):
    
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / f"order-{order.number}.json"
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=directory, delete=False
    ) as temporary:
        draft = Path(temporary.name)
        try:
            json.dump(order.to_record(), temporary, indent=2)
            temporary.write("\n")
            temporary.close()
            # Publish the receipt only after the complete JSON is written.
            draft.replace(destination)
        finally:
            temporary.close()
            draft.unlink(missing_ok=True)
    return destination
