from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle
from reportlab.lib.units import mm

from pathlib import Path
from datetime import datetime

from .invoice_data import InvoiceData


class PDFInvoiceGenerator:
    """
    Handles creation of a PDF invoice using reportlab.
    """

    def __init__(self, output_dir: str | Path = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate(self, invoice: InvoiceData) -> Path:
        """
        Create a PDF invoice and return the path to the generated file.
        """
        filename = f"invoice_{invoice.details.invoice_number}.pdf"
        filepath = self.output_dir / filename

        c = canvas.Canvas(str(filepath), pagesize=A4)
        width, height = A4

        # DRAW HEADER
        self._draw_header(c, invoice, width, height)

        # DRAW CUSTOMER INFO
        self._draw_customer_info(c, invoice, width, height)

        # DRAW ITEMS TABLE
        self._draw_items_table(c, invoice, width, height)

        # DRAW TOTALS SECTION
        self._draw_totals(c, invoice, width, height)

        c.showPage()
        c.save()

        return filepath

    # --------------------------------------------------------------
    # HEADER (Company, invoice number, date)
    # --------------------------------------------------------------
    def _draw_header(self, c: canvas.Canvas, invoice: InvoiceData, width, height):
        c.setFont("Helvetica-Bold", 18)
        c.drawString(30 * mm, height - 30 * mm, "SMART INVOICE")

        c.setFont("Helvetica", 10)
        c.drawString(30 * mm, height - 40 * mm, f"Invoice Number: {invoice.details.invoice_number}")
        c.drawString(30 * mm, height - 46 * mm, f"Date: {datetime.now().strftime('%Y-%m-%d')}")

    # --------------------------------------------------------------
    # CUSTOMER INFORMATION
    # --------------------------------------------------------------
    def _draw_customer_info(self, c: canvas.Canvas, invoice: InvoiceData, width, height):
        c.setFont("Helvetica-Bold", 12)
        c.drawString(30 * mm, height - 60 * mm, "Bill To:")

        c.setFont("Helvetica", 10)
        d = invoice.details

        c.drawString(30 * mm, height - 67 * mm, d.customer_name)
        c.drawString(30 * mm, height - 73 * mm, d.customer_address_line1)
        c.drawString(30 * mm, height - 79 * mm, d.customer_address_line2)
        c.drawString(30 * mm, height - 85 * mm, d.customer_email)

    # --------------------------------------------------------------
    # ITEMS TABLE
    # --------------------------------------------------------------
    def _draw_items_table(self, c: canvas.Canvas, invoice: InvoiceData, width, height):
        data = [["Description", "Qty", "Unit Price", "Total"]]

        for item in invoice.items:
            data.append([
                item.description,
                str(item.quantity),
                f"{invoice.details.currency} {item.unit_price:.2f}",
                f"{invoice.details.currency} {item.total:.2f}",
            ])

        table = Table(data, colWidths=[90 * mm, 20 * mm, 30 * mm, 30 * mm])

        style = TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.gray),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
            ("ALIGN", (0, 0), (0, -1), "LEFT"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
            ("BOX", (0, 0), (-1, -1), 0.25, colors.black),
            ("GRID", (0, 0), (-1, -1), 0.25, colors.black),
        ])

        table.setStyle(style)
        table.wrapOn(c, 30 * mm, height - 120 * mm)
        table.drawOn(c, 30 * mm, height - 130 * mm)

    # --------------------------------------------------------------
    # TOTALS SECTION
    # --------------------------------------------------------------
    def _draw_totals(self, c: canvas.Canvas, invoice: InvoiceData, width, height):
        y = 70 * mm

        details = [
            ("Subtotal", invoice.subtotal),
            (f"Tax ({invoice.details.tax_rate * 100:.0f}%)", invoice.tax_amount),
            (f"Discount ({invoice.details.discount_rate * 100:.0f}%)", invoice.discount_amount),
            ("Total", invoice.total),
        ]

        c.setFont("Helvetica-Bold", 12)
        c.drawString(120 * mm, y + 20, "Totals")

        c.setFont("Helvetica", 10)

        for label, amount in details:
            c.drawString(120 * mm, y, f"{label}:")
            c.drawRightString(
                190 * mm,
                y,
                f"{invoice.details.currency} {amount:.2f}",
            )
            y -= 6 * mm
