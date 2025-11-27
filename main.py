import argparse
from pathlib import Path

from smartinvoice.invoice_builder import generate_invoice_from_csv


def main() -> None:
    """
    Top-level entry point for the SmartInvoice generator.

    Usage:
        python main.py data/sample_invoice.csv -o output
    """
    parser = argparse.ArgumentParser(
        description="SmartInvoice Generator - create a PDF invoice from a CSV file."
    )

    parser.add_argument(
        "csv_file",
        type=str,
        help="Path to the CSV file containing invoice items.",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=str,
        default="output",
        help="Directory where the generated PDF will be saved.",
    )

    args = parser.parse_args()

    csv_path = Path(args.csv_file)

    if not csv_path.exists():
        print(f"[ERROR] CSV file not found: {csv_path}")
        raise SystemExit(1)

    pdf_path = generate_invoice_from_csv(csv_path, args.output)

    print(f"[OK] Invoice generated: {pdf_path}")


if __name__ == "__main__":
    main()
