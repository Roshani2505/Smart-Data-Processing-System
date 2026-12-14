import os
import pandas as pd

from io import BytesIO
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.utils import get_column_letter


def generate_report(df):

    # Create a copy of dataset
    df = df.copy()

    # Calculate total sales
    df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

    # Generate summary
    summary = pd.DataFrame({
        "Metric": [
            "Total Orders",
            "Total Revenue",
            "Average Order Value"
        ],
        "Value": [
            len(df),
            df["Total_Sales"].sum(),
            df["Total_Sales"].mean()
        ]
    })

    # Region-wise sales
    region_sales = (
        df.groupby("Region")["Total_Sales"]
        .sum()
        .reset_index()
    )

    # Product-wise sales
    product_sales = (
        df.groupby("Product")["Quantity"]
        .sum()
        .reset_index()
    )

    # Create Excel file in memory
    output = BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:

        df.to_excel(
            writer,
            sheet_name="Sales Data",
            index=False
        )

        summary.to_excel(
            writer,
            sheet_name="Summary",
            index=False
        )

        region_sales.to_excel(
            writer,
            sheet_name="Region Analysis",
            index=False
        )

        product_sales.to_excel(
            writer,
            sheet_name="Product Analysis",
            index=False
        )

    # Load workbook
    output.seek(0)
    workbook = load_workbook(output)

    # Define formatting styles
    header_fill = PatternFill(
        start_color="1F4E78",
        end_color="1F4E78",
        fill_type="solid"
    )

    header_font = Font(
        bold=True,
        color="FFFFFF",
        size=11
    )

    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    # Format all worksheets
    for sheet in workbook.worksheets:

        for cell in sheet[1]:

            cell.font = header_font
            cell.fill = header_fill

            cell.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

            cell.border = thin_border

        for row in sheet.iter_rows(min_row=2):

            for cell in row:

                cell.border = thin_border

                cell.alignment = Alignment(
                    vertical="center"
                )

        # Adjust column widths
        for column in sheet.columns:

            max_length = 0

            column_letter = get_column_letter(
                column[0].column
            )

            for cell in column:

                if cell.value is not None:

                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            sheet.column_dimensions[
                column_letter
            ].width = max_length + 4

        # Freeze header row
        sheet.freeze_panes = "A2"

    # Currency formatting
    sales_sheet = workbook["Sales Data"]

    for row in range(2, sales_sheet.max_row + 1):

        sales_sheet[f"F{row}"].number_format = '₹#,##0.00'
        sales_sheet[f"I{row}"].number_format = '₹#,##0.00'

    summary_sheet = workbook["Summary"]

    for row in range(2, summary_sheet.max_row + 1):

        if summary_sheet[f"A{row}"].value in [
            "Total Revenue",
            "Average Order Value"
        ]:

            summary_sheet[f"B{row}"].number_format = '₹#,##0.00'

    region_sheet = workbook["Region Analysis"]

    for row in range(2, region_sheet.max_row + 1):

        region_sheet[f"B{row}"].number_format = '₹#,##0.00'

    # Save formatted workbook to memory
    final_output = BytesIO()

    workbook.save(final_output)

    final_output.seek(0)

    return final_output.getvalue()