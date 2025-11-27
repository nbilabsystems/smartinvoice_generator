from dataclasses import dataclass
from pathlib import Path
import csv
from typing import List


@dataclass
class InvoiceItem:
    """Represents a single line item on the invoice."""
    description: str
    quantity: int
    unit_price: float

    @property
    def total(self) -> float:
        """Return the total price for this item."""
        return self.quantity * self.unit_price


@dataclass
class InvoiceDetails:
    """Basic information about the invoice and customer."""
    invoice_number: str
    customer_name: str
    customer_email: str
    customer_address_line1: str
    customer_address_line2: str
    currency: str
    tax_rate: float       # e.g. 0.10 for 10%
    discount_rate: float  # e.g. 0.05 for 5%


@dataclass
class InvoiceData:
    """Complete invoice data: metadata + list of items."""
    details: InvoiceDetails
    items: List[InvoiceItem]

    @property
    def subtotal(self) -> float:
        """Sum of all item totals before tax and discount."""
        return sum(item.total for item in self.items)

    @property
    def tax_amount(self) -> float:
        """Tax amount based on subtotal and tax rate."""
        return self.subtotal * self.details.tax_rate

    @property
    def discount_amount(self) -> float:
        """Discount amount based on subtotal and discount rate."""
        return self.subtotal * self.details.discount_rate

    @property
    def total(self) -> float:
        """Final amount after tax and discount."""
        return self.subtotal + self.tax_amount - self.discount_amount


def load_invoice_from_csv(csv_path: str | Path) -> InvoiceData:
    """
    Load invoice line items from a CSV file.

    Expected CSV columns:
        description, quantity, unit_price

    For now, invoice/customer details are hard-coded here
    for simplicity. Later we can move them to a config file
    or a separate JSON/CSV.
    """
    path = Path(csv_path)

    if not path.exists():
        raise FileNotFoundError(f"Invoice CSV not found: {path}")

    items: List[InvoiceItem] = []

    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            # Skip completely empty rows, just in case
            if not row.get("description"):
                continue

            description = row["description"].strip()
            quantity = int(row["quantity"])
            unit_price = float(row["unit_price"])

            items.append(
                InvoiceItem(
                    description=description,
                    quantity=quantity,
                    unit_price=unit_price,
                )
            )

    # TODO: later we can make these dynamic (from a JSON or settings file)
    details = InvoiceDetails(
        invoice_number="INV-1001",
        customer_name="John Doe",
        customer_email="john.doe@example.com",
        customer_address_line1="123 Main Street",
        customer_address_line2="Doha, Qatar",
        currency="USD",
        tax_rate=0.10,        # 10% tax
        discount_rate=0.05,   # 5% discount
    )

    return InvoiceData(details=details, items=items)

    
