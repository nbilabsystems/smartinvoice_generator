import argparse
from pathlib import Path

from .invoice_builder import generate_invoice_from_csv


def main():
    parser = argparse.ArgumentParser(
        description="Generate a PDF invoice from a CSV file."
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
        return

    pdf_path = generate_invoice_from_csv(csv_path, args.output)

    print(f"[OK] Invoice generated: {pdf_path}")


if __name__ == "__main__":
    main()

