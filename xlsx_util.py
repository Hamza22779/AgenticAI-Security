"""Shared writers: CSV (UTF-8) and formatted XLSX (bold header, frozen header row, filters, wrapped text)."""
import csv, re
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)


def write_xlsx(path, sheets):
    """sheets: list of (name, header, rows, note). Bold header, frozen panes, filters, wrapped text."""
    wb = Workbook(); wb.remove(wb.active)
    thin = Side(style="thin", color="000000")
    for name, header, rows, note in sheets:
        ws = wb.create_sheet(name[:31])
        r0 = 1
        if note:
            ws.cell(1, 1, note).font = Font(italic=True, name="Times New Roman", size=10)
            ws.cell(1, 1).alignment = Alignment(wrap_text=True, vertical="top")
            if len(header) > 1:
                ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(header))
            ws.row_dimensions[1].height = max(30, 15 * (1 + len(note) // 140))
            r0 = 2
        for j, h in enumerate(header, 1):
            c = ws.cell(r0, j, h)
            c.font = Font(bold=True, name="Times New Roman", size=10)
            c.alignment = Alignment(wrap_text=True, vertical="bottom")
            c.border = Border(top=thin, bottom=thin)
        for i, row in enumerate(rows, r0 + 1):
            for j, v in enumerate(row, 1):
                if isinstance(v, str) and re.fullmatch(r"-?\d+", v) and len(v) < 10 and not v.startswith("0"):
                    v = int(v)
                elif isinstance(v, str) and re.fullmatch(r"-?\d+\.\d+", v):
                    v = float(v)
                c = ws.cell(i, j, v)
                c.font = Font(name="Times New Roman", size=10)
                c.alignment = Alignment(wrap_text=True, vertical="top")
        if rows:
            for j in range(1, len(header) + 1):
                ws.cell(r0 + len(rows), j).border = Border(bottom=thin)
        for j, h in enumerate(header, 1):
            L = max([len(str(h))] + [len(str(r[j - 1])) for r in rows if j - 1 < len(r)])
            ws.column_dimensions[get_column_letter(j)].width = max(8, min(60, L * 0.9 + 2))
        ws.freeze_panes = ws.cell(r0 + 1, 1)
        ws.auto_filter.ref = f"A{r0}:{get_column_letter(len(header))}{r0 + max(len(rows), 1)}"
    wb.save(path)
