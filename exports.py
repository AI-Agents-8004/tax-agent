import io
from models import TaxAnalysisResult


def to_excel(result: TaxAnalysisResult) -> bytes:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter

    wb = Workbook()
    BLUE  = "1D4ED8"
    LBLUE = "DBEAFE"
    GREEN = "16A34A"
    RED   = "DC2626"
    GRAY  = "F8FAFC"
    DARK  = "1E293B"

    thin = Side(style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    def hdr(cell, text, color=BLUE):
        cell.value = text
        cell.font = Font(bold=True, color="FFFFFF", size=10)
        cell.fill = PatternFill("solid", fgColor=color)
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border

    def lbl(cell, text):
        cell.value = text
        cell.font = Font(bold=True, color=DARK, size=10)
        cell.fill = PatternFill("solid", fgColor=LBLUE)
        cell.border = border

    def val(cell, value, num_fmt=None):
        cell.value = value
        cell.font = Font(color=DARK, size=10)
        cell.fill = PatternFill("solid", fgColor=GRAY)
        cell.border = border
        if num_fmt:
            cell.number_format = num_fmt

    def section_title(ws, row, col, text, span=4):
        ws.row_dimensions[row].height = 20
        c = ws.cell(row=row, column=col, value=text)
        c.font = Font(bold=True, color="FFFFFF", size=11)
        c.fill = PatternFill("solid", fgColor=BLUE)
        c.alignment = Alignment(vertical="center")
        c.border = border
        ws.merge_cells(start_row=row, start_column=col, end_row=row, end_column=col + span - 1)

    # ── Sheet 1: Summary ───────────────────────────────────────────────────────
    ws1 = wb.active
    ws1.title = "Tax Summary"
    ws1.column_dimensions["A"].width = 30
    ws1.column_dimensions["B"].width = 20
    ws1.column_dimensions["C"].width = 30
    ws1.column_dimensions["D"].width = 20

    tc = ws1.cell(row=1, column=1, value=f"TAX ANALYSIS REPORT — {result.country.upper()} {result.tax_year}")
    tc.font = Font(bold=True, size=14, color=BLUE)
    ws1.merge_cells("A1:D1")

    ws1.cell(row=2, column=1, value=f"Analysis ID: {result.analysis_id}")
    ws1.cell(row=2, column=3, value=f"Generated: {result.analysis_timestamp}")
    ws1.cell(row=3, column=1, value=f"Entity: {result.entity_type.title()}")
    ws1.cell(row=3, column=3, value=f"Currency: {result.currency}")

    row = 5
    section_title(ws1, row, 1, "INCOME SUMMARY", 4)
    row += 1
    income_rows = [
        ("Gross Salary", result.income.gross_salary),
        ("Business Income", result.income.business_income),
        ("Freelance Income", result.income.freelance_income),
        ("Rental Income", result.income.rental_income),
        ("Interest Income", result.income.interest_income),
        ("Dividend Income", result.income.dividend_income),
        ("Other Income", result.income.other_income),
        ("TOTAL GROSS INCOME", result.income.total_gross_income),
    ]
    for i, (label, value) in enumerate(income_rows):
        lbl(ws1.cell(row=row, column=1), label)
        val(ws1.cell(row=row, column=2), value, "#,##0.00")
        row += 1

    row += 1
    section_title(ws1, row, 1, "TAX CALCULATION", 4)
    row += 1
    calc = result.tax_calculation
    tax_rows = [
        ("Gross Income", calc.gross_income),
        ("Total Deductions", calc.total_deductions),
        ("Taxable Income", calc.taxable_income),
        ("Basic Tax", calc.basic_tax),
        ("Surcharge", calc.surcharge),
        ("Cess / Levy", calc.cess),
        ("Crypto Tax", calc.crypto_tax),
        ("Capital Gains Tax", calc.capital_gains_tax),
        ("TOTAL TAX LIABILITY", calc.total_tax_liability),
        ("TDS Already Paid", calc.tds_already_paid),
        ("Advance Tax Paid", calc.advance_tax_paid),
        ("TAX DUE (Self-Assessment)", calc.self_assessment_tax_due),
        ("REFUND DUE", calc.refund_due),
        ("Effective Tax Rate (%)", calc.effective_tax_rate),
    ]
    for label, value in tax_rows:
        lbl(ws1.cell(row=row, column=1), label)
        c = ws1.cell(row=row, column=2)
        val(c, value, "#,##0.00" if "%" not in label else "0.00")
        if "LIABILITY" in label or "DUE" in label:
            c.font = Font(bold=True, color=RED, size=10)
        if "REFUND" in label:
            c.font = Font(bold=True, color=GREEN, size=10)
        row += 1

    row += 1
    section_title(ws1, row, 1, "AUDIT & COMPLIANCE", 4)
    row += 1
    lbl(ws1.cell(row=row, column=1), "Compliance Score")
    val(ws1.cell(row=row, column=2), f"{result.audit.compliance_score}/100")
    row += 1
    lbl(ws1.cell(row=row, column=1), "Critical Issues")
    val(ws1.cell(row=row, column=2), result.audit.critical_issues)
    row += 1
    lbl(ws1.cell(row=row, column=1), "High Priority Issues")
    val(ws1.cell(row=row, column=2), result.audit.high_issues)
    row += 1
    lbl(ws1.cell(row=row, column=1), "Potential Tax Savings")
    val(ws1.cell(row=row, column=2), result.optimization.total_potential_savings, "#,##0.00")
    row += 1
    lbl(ws1.cell(row=row, column=1), "Recommended Filing Form")
    val(ws1.cell(row=row, column=2), result.filing.recommended_form)
    row += 1
    lbl(ws1.cell(row=row, column=1), "Filing Deadline")
    val(ws1.cell(row=row, column=2), result.filing.filing_deadline)

    # ── Sheet 2: Audit Findings ────────────────────────────────────────────────
    ws2 = wb.create_sheet("Audit Findings")
    ws2.column_dimensions["A"].width = 12
    ws2.column_dimensions["B"].width = 18
    ws2.column_dimensions["C"].width = 50
    ws2.column_dimensions["D"].width = 50
    ws2.column_dimensions["E"].width = 15

    for col, h in enumerate(["Severity", "Category", "Finding", "Recommendation", "Impact"], 1):
        hdr(ws2.cell(row=1, column=col), h)

    severity_colors = {"critical": "DC2626", "high": "EA580C", "medium": "CA8A04", "low": "16A34A", "info": "2563EB"}
    for i, finding in enumerate(result.audit.findings, start=2):
        fill_color = severity_colors.get(finding.severity, "64748B")
        c = ws2.cell(row=i, column=1, value=finding.severity.upper())
        c.font = Font(bold=True, color="FFFFFF", size=9)
        c.fill = PatternFill("solid", fgColor=fill_color)
        c.border = border
        for col, v in enumerate([finding.category, finding.finding, finding.recommendation, finding.potential_impact], 2):
            cell = ws2.cell(row=i, column=col, value=v)
            cell.alignment = Alignment(wrap_text=True)
            cell.border = border

    # ── Sheet 3: Optimization ──────────────────────────────────────────────────
    ws3 = wb.create_sheet("Tax Optimization")
    ws3.column_dimensions["A"].width = 10
    ws3.column_dimensions["B"].width = 18
    ws3.column_dimensions["C"].width = 25
    ws3.column_dimensions["D"].width = 50
    ws3.column_dimensions["E"].width = 20
    ws3.column_dimensions["F"].width = 15

    for col, h in enumerate(["Priority", "Category", "Title", "Description", "Action", "Est. Savings"], 1):
        hdr(ws3.cell(row=1, column=col), h, color=GREEN)

    priority_colors = {"high": "DC2626", "medium": "CA8A04", "low": "16A34A"}
    for i, s in enumerate(result.optimization.suggestions, start=2):
        fill = PatternFill("solid", fgColor="F0FDF4" if i % 2 == 0 else "DCFCE7")
        c = ws3.cell(row=i, column=1, value=s.priority.upper())
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=priority_colors.get(s.priority, "64748B"))
        c.border = border
        for col, v in enumerate([s.category, s.title, s.description, s.action_required, s.estimated_savings], 2):
            cell = ws3.cell(row=i, column=col, value=v)
            cell.fill = fill
            cell.alignment = Alignment(wrap_text=True)
            cell.border = border
            if col == 6 and v:
                cell.number_format = "#,##0.00"

    # ── Sheet 4: Capital Gains ─────────────────────────────────────────────────
    ws4 = wb.create_sheet("Capital Gains")
    cg_headers = ["Asset Type", "Asset Name", "Qty", "Buy Date", "Sell Date", "Buy Price", "Sell Price", "Gain/Loss", "Type", "Tax Rate", "Tax"]
    for col, h in enumerate(cg_headers, 1):
        hdr(ws4.cell(row=1, column=col), h)
        ws4.column_dimensions[get_column_letter(col)].width = 14

    for i, tx in enumerate(result.capital_gains.transactions, start=2):
        fill = PatternFill("solid", fgColor="F8FAFC" if i % 2 == 0 else "FFFFFF")
        values = [tx.asset_type, tx.asset_name, tx.quantity, tx.purchase_date, tx.sale_date,
                  tx.purchase_price, tx.sale_price, tx.gain_loss, tx.gain_type, tx.applicable_tax_rate, tx.tax_liability]
        for col, v in enumerate(values, 1):
            cell = ws4.cell(row=i, column=col, value=v)
            cell.fill = fill
            cell.border = border

    # ── Sheet 5: Crypto ────────────────────────────────────────────────────────
    ws5 = wb.create_sheet("Crypto Transactions")
    cr_headers = ["Date", "Type", "Asset", "Quantity", "Price (INR)", "Value", "Cost Basis", "Gain/Loss", "TDS", "Taxable"]
    for col, h in enumerate(cr_headers, 1):
        hdr(ws5.cell(row=1, column=col), h, color="7C3AED")
        ws5.column_dimensions[get_column_letter(col)].width = 14

    for i, tx in enumerate(result.crypto.transactions, start=2):
        fill = PatternFill("solid", fgColor="F5F3FF" if i % 2 == 0 else "EDE9FE")
        values = [tx.date, tx.type, tx.asset, tx.quantity, tx.price_inr, tx.proceeds,
                  tx.cost_basis, tx.gain_loss, tx.tds_amount, "Yes" if tx.taxable else "No"]
        for col, v in enumerate(values, 1):
            cell = ws5.cell(row=i, column=col, value=v)
            cell.fill = fill
            cell.border = border

    # ── Sheet 6: Deductions ────────────────────────────────────────────────────
    ws6 = wb.create_sheet("Deductions")
    for col, h in enumerate(["Section", "Description", "Claimed", "Max Allowed", "Eligible", "Notes"], 1):
        hdr(ws6.cell(row=1, column=col), h, color="0F766E")
        ws6.column_dimensions[get_column_letter(col)].width = 18

    for i, d in enumerate(result.deductions.items, start=2):
        fill = PatternFill("solid", fgColor="F0FDFA" if i % 2 == 0 else "CCFBF1")
        for col, v in enumerate([d.section, d.description, d.amount_claimed, d.max_allowed, d.eligible_amount, d.notes], 1):
            cell = ws6.cell(row=i, column=col, value=v)
            cell.fill = fill
            cell.border = border

    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return buf.read()


def to_csv(result: TaxAnalysisResult) -> bytes:
    import csv
    buf = io.StringIO()
    w = csv.writer(buf)

    w.writerow([f"TAX ANALYSIS — {result.country.upper()} — {result.tax_year}"])
    w.writerow(["Analysis ID", result.analysis_id])
    w.writerow(["Currency", result.currency])
    w.writerow([])

    w.writerow(["=== INCOME ==="])
    w.writerow(["Total Gross Income", result.income.total_gross_income])
    w.writerow([])

    w.writerow(["=== TAX CALCULATION ==="])
    c = result.tax_calculation
    for label, value in [
        ("Gross Income", c.gross_income), ("Deductions", c.total_deductions),
        ("Taxable Income", c.taxable_income), ("Basic Tax", c.basic_tax),
        ("Surcharge", c.surcharge), ("Cess", c.cess),
        ("Total Tax Liability", c.total_tax_liability),
        ("TDS Paid", c.tds_already_paid), ("Refund Due", c.refund_due),
        ("Self Assessment Tax Due", c.self_assessment_tax_due),
        ("Effective Tax Rate (%)", c.effective_tax_rate),
    ]:
        w.writerow([label, value])
    w.writerow([])

    w.writerow(["=== AUDIT FINDINGS ==="])
    w.writerow(["Compliance Score", f"{result.audit.compliance_score}/100"])
    w.writerow(["Severity", "Category", "Finding", "Recommendation"])
    for f in result.audit.findings:
        w.writerow([f.severity, f.category, f.finding, f.recommendation])
    w.writerow([])

    w.writerow(["=== OPTIMIZATION SUGGESTIONS ==="])
    w.writerow(["Priority", "Title", "Estimated Savings", "Action"])
    for s in result.optimization.suggestions:
        w.writerow([s.priority, s.title, s.estimated_savings, s.action_required])
    w.writerow([])

    w.writerow(["=== CAPITAL GAINS ==="])
    w.writerow(["Asset", "Buy Date", "Sell Date", "Gain/Loss", "Type", "Tax"])
    for tx in result.capital_gains.transactions:
        w.writerow([tx.asset_name, tx.purchase_date, tx.sale_date, tx.gain_loss, tx.gain_type, tx.tax_liability])
    w.writerow([])

    w.writerow(["=== CRYPTO TRANSACTIONS ==="])
    w.writerow(["Date", "Type", "Asset", "Qty", "Value", "Gain/Loss", "TDS"])
    for tx in result.crypto.transactions:
        w.writerow([tx.date, tx.type, tx.asset, tx.quantity, tx.proceeds, tx.gain_loss, tx.tds_amount])

    return buf.getvalue().encode("utf-8-sig")
