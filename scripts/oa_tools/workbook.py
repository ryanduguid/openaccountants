"""What both verification-workbook generators do before saving."""


def keep_text(workbook) -> None:
    """Store every formula as the text it came from. Neither workbook has formulas of its own, so
    one can only be guide text that starts with "=", and it would run when an accountant opens the file."""
    for sheet in workbook:
        for row in sheet.iter_rows():
            for cell in row:
                if cell.data_type == "f":
                    cell.data_type = "s"
                    cell.quotePrefix = True  # Still text after someone edits the cell.
