from __future__ import annotations

from pathlib import Path
import logging

from .invoice_data import load_invoice_from_csv, InvoiceData
from .pdf_generator import PDFInvoiceGenerator


# Set up a simple logger for this module
LOG_DIR = Path("logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "invoices.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)


def generate_invoice_from_csv(
    csv_path: str | Path,
    output_dir: str | Path = "output",
) -> Path:
    """
    High-level helper that:
      1. Loads invoice data from a CSV file
      2. Generates a PDF invoice in the output directory
      3. Logs the operation
    Returns the path to the generated PDF file.
    """
    csv_path = Path(csv_path)

    logging.info(f"Loading invoice data from CSV: {csv_path}")
    invoice: InvoiceData = load_invoice_from_csv(csv_path)

    generator = PDFInvoiceGenerator(output_dir=output_dir)
    pdf_path = generator.generate(invoice)

    logging.info(f"Generated invoice PDF: {pdf_path}")

    return pdf_path

