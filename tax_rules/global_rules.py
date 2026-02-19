from .india import INDIA_TAX_RULES
from .usa import USA_TAX_RULES

UK_TAX_RULES = """
=== UK TAX RULES (Tax Year 2024-25) ===
CURRENCY: GBP.

── INCOME TAX BANDS ─────────────────────────────────────────────────────────────
Personal Allowance: £12,570 (nil tax)
Basic Rate (20%): £12,571 – £50,270
Higher Rate (40%): £50,271 – £125,140
Additional Rate (45%): Over £125,140
Personal Allowance tapers to £0 for income over £125,140

── CAPITAL GAINS TAX ────────────────────────────────────────────────────────────
Annual Exempt Amount 2024-25: £3,000 (reduced from £6,000)
Basic rate taxpayers: 10% (18% for residential property)
Higher rate taxpayers: 20% (24% for residential property)
Business Asset Disposal Relief (entrepreneurs relief): 10% up to £1M lifetime limit

── CRYPTO TAX ────────────────────────────────────────────────────────────────────
HMRC treats crypto as a capital asset (not currency).
Taxable events: Disposal (sell), crypto-to-crypto swap, payment for goods
Non-taxable: Buy, transfer between own wallets
Mining/staking: Treated as income (income tax rates apply)
Airdrops: Income tax if received in exchange for service; otherwise CGT on disposal
HMRC pooling method (Section 104): Average cost basis for same-asset pools
Same-day rule and 30-day rule (Bed and Breakfast) to prevent wash sales
Annual CGT allowance applies to crypto gains

── DEDUCTIONS & RELIEFS ──────────────────────────────────────────────────────────
ISA: £20,000 annual limit (tax-free growth and income)
Pension: Up to £60,000/year (100% of earnings), with tax relief
Marriage Allowance: Transfer £1,260 of personal allowance to spouse
Gift Aid: Donations effectively tax-free, charity reclaims basic rate tax
Trading Allowance: £1,000 of trading/miscellaneous income tax-free
Property Allowance: £1,000 of property income tax-free

── NATIONAL INSURANCE ────────────────────────────────────────────────────────────
Class 1 (employees): 8% on £12,570–£50,270; 2% above
Class 2 (self-employed): £3.45/week if profits > £12,570
Class 4 (self-employed): 6% on £12,570–£50,270; 2% above

── FILING ────────────────────────────────────────────────────────────────────────
Self Assessment Tax Return (SA100)
Deadline: January 31 (online), October 31 (paper)
Payment: January 31 (balancing payment + first POA), July 31 (second POA)
"""

AUSTRALIA_TAX_RULES = """
=== AUSTRALIA TAX RULES (FY 2024-25) ===
CURRENCY: AUD.

── INCOME TAX RATES ──────────────────────────────────────────────────────────────
Tax-Free Threshold: $18,200
$18,201 – $45,000: 19%
$45,001 – $135,000: 32.5%
$135,001 – $190,000: 37%
Over $190,000: 45%
Medicare Levy: 2% of taxable income
Low Income Tax Offset (LITO): Up to $700
Low & Middle Income Tax Offset (LMITO): Ended FY2021-22

── CAPITAL GAINS TAX ────────────────────────────────────────────────────────────
CGT is part of income tax (gains added to assessable income).
CGT Discount: 50% discount for assets held > 12 months (individuals & trusts)
Small Business CGT Concessions available
Main residence exemption: Principal home generally exempt

── CRYPTO TAX ────────────────────────────────────────────────────────────────────
ATO treats crypto as property (CGT asset).
Taxable events: Sell for AUD, crypto-to-crypto swap, using crypto for purchases
Non-taxable: Buying, holding, transfers between own wallets
Personal use asset: Exempt if crypto bought and used for personal use quickly (rare)
Mining: Assessable income at market value when received
Staking/DeFi: Income when received; cost basis = market value at receipt
50% CGT discount applies to crypto held > 12 months
Record keeping: Must keep records of all transactions
FIFO / specific identification allowed

── DEDUCTIONS ────────────────────────────────────────────────────────────────────
Work-related expenses (must have receipts for >$300)
Home office expenses
Superannuation contributions (concessional cap: $30,000/year at 15% tax)
Negative gearing on investment properties
Income protection insurance premiums
Self-education expenses

── FILING ────────────────────────────────────────────────────────────────────────
Tax Return due: October 31 each year
Lodged through myTax (online) or tax agent (extended deadline)
TFN (Tax File Number) required
"""

SINGAPORE_TAX_RULES = """
=== SINGAPORE TAX RULES (YA 2024) ===
CURRENCY: SGD.

── INCOME TAX RATES (Resident Individual) ───────────────────────────────────────
First $20,000: 0%
Next $10,000 (up to $30K): 2%
Next $10,000 (up to $40K): 3.5%
Next $40,000 (up to $80K): 7%
Next $40,000 (up to $120K): 11.5%
Next $40,000 (up to $160K): 15%
Next $40,000 (up to $200K): 18%
Next $40,000 (up to $240K): 19%
Next $40,000 (up to $280K): 19.5%
Next $40,000 (up to $320K): 20%
Over $320,000: 22% (rising to 24% from YA 2024 for income over $1M)

── CAPITAL GAINS ────────────────────────────────────────────────────────────────
NO capital gains tax in Singapore.
Gains from sale of investments are generally not taxable.
Exception: If trading is frequent/systematic, IRAS may deem it income (trader vs investor).

── CRYPTO TAX ────────────────────────────────────────────────────────────────────
No specific crypto tax legislation.
General principle: If crypto gains are capital in nature → NOT taxable.
If crypto trading is a business activity (frequent, systematic) → Income tax applies.
Payment tokens used for business transactions: GST may apply.
Utility tokens, security tokens: Case-by-case basis.
Mining/staking: May be treated as income if done as a business.
IRAS guidance: Long-term holders generally not taxed; active traders may be.

── DEDUCTIONS & RELIEFS ──────────────────────────────────────────────────────────
Earned Income Relief: Up to $3,000 (working adults)
CPF (Central Provident Fund): Compulsory contributions, tax deductible
SRS (Supplementary Retirement Scheme): Up to $15,300/year (citizens/PR), $35,700 (foreigners)
Life insurance relief, course fees relief, NSman relief

── GST ──────────────────────────────────────────────────────────────────────────
GST Rate: 9% (from 2024)
Registration threshold: SGD 1M annual turnover

── FILING ────────────────────────────────────────────────────────────────────────
Income Tax Return (Form B / Form B1)
Deadline: April 15 (paper), April 18 (online)
"""

UAE_TAX_RULES = """
=== UAE TAX RULES (2024) ===
CURRENCY: AED.

── PERSONAL INCOME TAX ──────────────────────────────────────────────────────────
NO personal income tax in UAE.
Salaries, investments, rental income, capital gains: ALL tax-free for individuals.

── CORPORATE TAX (from June 2023) ───────────────────────────────────────────────
0%: Taxable income up to AED 375,000
9%: Taxable income above AED 375,000
Free Zone companies: 0% if meeting qualifying income criteria (Qualifying Free Zone Person)
Multinationals (Pillar Two): 15% minimum effective tax rate (large MNEs)

── VAT ──────────────────────────────────────────────────────────────────────────
Standard Rate: 5%
Zero-rated: Certain food items, healthcare, education, exports
Exempt: Residential properties (bare land), local passenger transport
Registration threshold: AED 375,000 annual taxable supplies

── CRYPTO TAX ────────────────────────────────────────────────────────────────────
No personal income tax → Crypto gains are tax-free for individuals.
UAE is a crypto-friendly jurisdiction (VARA — Virtual Assets Regulatory Authority).
Corporate crypto activities may be subject to 9% corporate tax.
Free Zone crypto businesses may qualify for 0% tax.
VAT may apply to certain crypto-related services.

── DOUBLE TAXATION TREATIES ─────────────────────────────────────────────────────
UAE has 140+ tax treaties. Key consideration for residents from high-tax countries.
Tax residency certificate available for UAE residents.

── ECONOMIC SUBSTANCE REGULATIONS ───────────────────────────────────────────────
Relevant for certain business activities conducted in UAE by foreign entities.
"""

CANADA_TAX_RULES = """
=== CANADA TAX RULES (Tax Year 2024) ===
CURRENCY: CAD.

── FEDERAL INCOME TAX BRACKETS (2024) ──────────────────────────────────────────
$0 – $55,867: 15%
$55,868 – $111,733: 20.5%
$111,734 – $154,906: 26%
$154,907 – $220,000: 29%
Over $220,000: 33%
+ Provincial taxes (vary by province, typically 6%–25% additional)
Basic Personal Amount: $15,705

── CAPITAL GAINS ────────────────────────────────────────────────────────────────
Inclusion Rate: 50% of capital gains are taxable (added to income) for individuals
For gains over $250,000: 2/3 inclusion rate applies (from Budget 2024)
Principal residence: Exempt from capital gains
Lifetime Capital Gains Exemption (LCGE): $1.25M for qualifying small business shares/farm property

── CRYPTO TAX ────────────────────────────────────────────────────────────────────
CRA treats crypto as a commodity (not currency).
Capital gains tax applies (50% or 2/3 inclusion rate).
Business income if trading is systematic/frequent: fully taxable.
Mining: Business income or hobby income depending on scale.
Staking/DeFi: Income when received; cost basis established.
FIFO / specific identification allowed.

── DEDUCTIONS ────────────────────────────────────────────────────────────────────
RRSP: Registered Retirement Savings Plan (18% of prior year income, max $31,560 for 2024)
TFSA: Tax-Free Savings Account ($7,000/year, all growth tax-free)
FHSA: First Home Savings Account ($8,000/year, max $40,000 lifetime)
CPP contributions: Deductible
Union dues, professional fees

── FILING ────────────────────────────────────────────────────────────────────────
T1 General Return
Deadline: April 30 (most individuals), June 15 (self-employed, but tax due April 30)
CRA My Account for online filing
"""

GERMANY_TAX_RULES = """
=== GERMANY TAX RULES (2024) ===
CURRENCY: EUR.

── INCOME TAX ───────────────────────────────────────────────────────────────────
Progressive scale from 0% to 45%.
Basic allowance (Grundfreibetrag): €11,604 (2024)
14% – 42% on income €11,605 – €277,825
Flat 42% (Reichensteuer on income >€277,826)
45% on income over €277,826 (richness surcharge starts)
Solidarity surcharge: 5.5% on income tax (exempted for most since 2021)
Church tax: 8–9% of income tax (optional, for members)

── CAPITAL GAINS ────────────────────────────────────────────────────────────────
Flat tax (Abgeltungsteuer): 25% + 5.5% solidarity surcharge = ~26.375% on capital gains
Applies to: Shares, bonds, dividends, savings interest
Saver's allowance (Sparerpauschbetrag): €1,000 (single), €2,000 (married) — tax-free

── CRYPTO TAX ────────────────────────────────────────────────────────────────────
Crypto is classified as "private assets" (Privatvermögen).
HELD > 1 YEAR: Tax-free (Haltefrist) — no CGT regardless of gain amount.
HELD ≤ 1 YEAR: Taxed at personal income tax rate (14%–45%).
Tax-free limit for short-term gains: €600 per year (if exceeded, full amount is taxable).
Staking/lending: Extends holding period to 10 years for some interpretations.
Mining: Business income if done commercially; hobby mining under €256 tax-free.
FIFO method for cost basis.
Crypto-to-crypto swaps: Taxable disposal event.

── FILING ────────────────────────────────────────────────────────────────────────
Einkommensteuererklärung (Income Tax Return)
Deadline: July 31 (basic), February 28 next year (with tax advisor)
ELSTER: Official online tax portal
"""


SUPPORTED_COUNTRIES = {
    "india": {
        "name": "India",
        "code": "IN",
        "currency": "INR",
        "tax_year_format": "FY YYYY-YY (e.g., FY 2024-25)",
        "crypto_tax_regime": "30% flat on all VDA gains, no loss setoff",
        "notes": "Primary focus. Old vs New regime comparison provided.",
        "rules": INDIA_TAX_RULES,
    },
    "usa": {
        "name": "United States",
        "code": "US",
        "currency": "USD",
        "tax_year_format": "Calendar year YYYY (e.g., 2024)",
        "crypto_tax_regime": "Capital gains tax (property treatment). FIFO default.",
        "notes": "Federal tax only. State tax varies.",
        "rules": USA_TAX_RULES,
    },
    "uk": {
        "name": "United Kingdom",
        "code": "GB",
        "currency": "GBP",
        "tax_year_format": "FY YYYY-YY (e.g., 2024-25, Apr to Apr)",
        "crypto_tax_regime": "CGT on disposals. Pooling method. £3,000 annual exempt.",
        "notes": "HMRC Self Assessment.",
        "rules": UK_TAX_RULES,
    },
    "australia": {
        "name": "Australia",
        "code": "AU",
        "currency": "AUD",
        "tax_year_format": "FY YYYY-YY (e.g., 2024-25, Jul to Jun)",
        "crypto_tax_regime": "CGT. 50% discount for >12 months holding. ATO guidelines.",
        "notes": "Medicare Levy applies.",
        "rules": AUSTRALIA_TAX_RULES,
    },
    "singapore": {
        "name": "Singapore",
        "code": "SG",
        "currency": "SGD",
        "tax_year_format": "YA YYYY (Year of Assessment, e.g., YA 2024)",
        "crypto_tax_regime": "No CGT. Long-term holders generally not taxed. Traders may be.",
        "notes": "No capital gains tax. Crypto-friendly jurisdiction.",
        "rules": SINGAPORE_TAX_RULES,
    },
    "uae": {
        "name": "United Arab Emirates",
        "code": "AE",
        "currency": "AED",
        "tax_year_format": "Calendar year YYYY",
        "crypto_tax_regime": "Tax-free for individuals. Corporate tax 9% may apply.",
        "notes": "No personal income tax. Corporate tax from June 2023.",
        "rules": UAE_TAX_RULES,
    },
    "canada": {
        "name": "Canada",
        "code": "CA",
        "currency": "CAD",
        "tax_year_format": "Calendar year YYYY (e.g., 2024)",
        "crypto_tax_regime": "50% or 2/3 capital gains inclusion. Business income if frequent trading.",
        "notes": "Federal + provincial tax. RRSP/TFSA available.",
        "rules": CANADA_TAX_RULES,
    },
    "germany": {
        "name": "Germany",
        "code": "DE",
        "currency": "EUR",
        "tax_year_format": "Calendar year YYYY (e.g., 2024)",
        "crypto_tax_regime": "Tax-free if held >1 year. Income tax rate if <1 year.",
        "notes": "Very favourable for long-term crypto holders.",
        "rules": GERMANY_TAX_RULES,
    },
}


def get_country_rules(country: str) -> dict:
    """Return rules for a country. Falls back to generic rules if not found."""
    key = country.lower().strip()
    # Try aliases
    aliases = {
        "us": "usa", "united states": "usa", "america": "usa",
        "in": "india", "भारत": "india",
        "gb": "uk", "united kingdom": "uk", "england": "uk", "britain": "uk",
        "au": "australia",
        "sg": "singapore",
        "ae": "uae", "dubai": "uae", "emirates": "uae",
        "ca": "canada",
        "de": "germany", "deutschland": "germany",
    }
    key = aliases.get(key, key)
    return SUPPORTED_COUNTRIES.get(key, {
        "name": country.title(),
        "code": "XX",
        "currency": "USD",
        "tax_year_format": "Calendar year YYYY",
        "crypto_tax_regime": "Refer to local regulations",
        "notes": "Country not in primary support list. General analysis provided.",
        "rules": f"""
=== {country.upper()} TAX RULES ===
Specific rules for {country} are not in the knowledge base.
Perform analysis based on general international tax principles:
- Income is generally taxable in the country of residence
- Capital gains may be taxed differently from ordinary income
- Crypto is increasingly treated as a taxable asset globally
- Always recommend consulting a local tax professional for country-specific advice.
""",
    })
