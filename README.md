# Taxation Agent

An AI-powered tax analysis agent that processes your financial documents and delivers a complete tax picture — income calculation, deduction analysis, capital gains, crypto tax, compliance audit, and optimization suggestions. Built for individuals and businesses across multiple countries, with primary depth for India.

Upload your documents. Get your taxes done.

---

## Live Deployment

| | URL |
|---|---|
| **Base URL** | `https://taxation-agent.onrender.com` |
| **API Docs** | `https://taxation-agent.onrender.com/docs` |
| **Health Check** | `https://taxation-agent.onrender.com/health` |
| **Supported Countries** | `https://taxation-agent.onrender.com/countries` |
| **Analyze (Main)** | `https://taxation-agent.onrender.com/analyze` |
| **A2A Agent Card** | `https://taxation-agent.onrender.com/.well-known/agent.json` |
| **A2A Task Endpoint** | `https://taxation-agent.onrender.com/a2a` |
| **MCP Endpoint** | `https://taxation-agent.onrender.com/sse` |

---

## Table of Contents

- [What It Does](#what-it-does)
- [Supported Countries](#supported-countries)
- [What to Give the Agent](#what-to-give-the-agent)
  - [Always Required](#always-required)
  - [Scenario 1 — Salaried Employee](#scenario-1--salaried-employee)
  - [Scenario 2 — Stock Market Trader](#scenario-2--stock-market-trader)
  - [Scenario 3 — Crypto Investor or Trader](#scenario-3--crypto-investor-or-trader)
  - [Scenario 4 — Business Owner or Freelancer](#scenario-4--business-owner-or-freelancer)
  - [Scenario 5 — Property Sale](#scenario-5--property-sale)
  - [Scenario 6 — NRI or Foreign Income](#scenario-6--nri-or-foreign-income)
  - [Scenario 7 — Complete Analysis (All Documents)](#scenario-7--complete-analysis-all-documents)
- [What the Agent Returns](#what-the-agent-returns)
- [API Reference](#api-reference)
- [Output Formats](#output-formats)
- [MCP Integration](#mcp-integration)
- [A2A Integration](#a2a-integration)
- [Local Development](#local-development)
- [Environment Variables](#environment-variables)
- [Deployment](#deployment)
- [Project Structure](#project-structure)
- [Tax Rules Coverage](#tax-rules-coverage)
- [Error Handling](#error-handling)

---

## What It Does

Most people do not know how much tax they owe, which deductions they are missing, or whether their crypto trades are compliant. This agent solves all of that in one API call.

You upload your financial documents — salary slips, trading reports, crypto CSVs, bank statements, investment proofs — and the agent:

1. **Reads** every document using AI vision (no manual data entry)
2. **Classifies** each document automatically (no need to label them)
3. **Extracts** all financial data — income, gains, losses, TDS paid, deductions
4. **Applies** the exact tax rules for your country and tax year
5. **Calculates** your precise tax liability with a slab-by-slab breakdown
6. **Audits** your documents for compliance issues, mismatches, and red flags
7. **Optimizes** by surfacing every legal deduction and saving you missed
8. **Delivers** a structured report as JSON, Excel (6 sheets), or CSV

```
Your Documents (PDF / CSV / Images)
            ↓
    AI Document Reader
            ↓
  Financial Data Extraction
            ↓
  Country Tax Rules Engine
            ↓
 ┌──────────────────────────┐
 │  Income Calculation      │
 │  Capital Gains Tax       │
 │  Crypto Tax              │
 │  Deduction Analysis      │
 │  Compliance Audit        │
 │  Optimization Report     │
 └──────────────────────────┘
            ↓
  JSON / Excel / CSV Report
```

---

## Supported Countries

| Country | Currency | Crypto Tax Regime | Notes |
|---|---|---|---|
| **India** | INR | 30% flat on all VDA gains. No loss set-off. 1% TDS. | Primary depth. Old vs New regime comparison. All India-specific deductions. |
| **USA** | USD | Property treatment. LTCG/STCG based on holding period. FIFO default. | Federal tax. Form 1040, Schedule D, Form 8949. |
| **UK** | GBP | CGT on disposals. HMRC pooling method. £3,000 annual exempt amount. | Self Assessment SA100. |
| **Australia** | AUD | CGT with 50% discount for assets held > 12 months. ATO guidelines. | Medicare levy included. |
| **Singapore** | SGD | No CGT. Long-term holders generally not taxed. Active traders may be. | Most crypto-friendly jurisdiction. |
| **UAE** | AED | Tax-free for individuals. Corporate tax 9% may apply to businesses. | No personal income tax. |
| **Canada** | CAD | 50% or 2/3 capital gains inclusion rate. | Federal + provincial tax. RRSP/TFSA. |
| **Germany** | EUR | Tax-free if held > 1 year. Income tax rate if held < 1 year. | Most favourable for long-term crypto holders. |

---

## What to Give the Agent

### Always Required

Every request needs these three things:

| Input | Type | Example |
|---|---|---|
| `country` | Text | `india`, `usa`, `uk`, `australia`, `singapore`, `uae`, `canada`, `germany` |
| `tax_year` | Text | `2024-25` (India) · `2024` (USA, UK, Canada, Germany) · `2024-25` (UK/AU) |
| `files` | File upload | One or more documents (see scenarios below) |

**Optional inputs that improve accuracy:**

| Input | Type | Default | When to use |
|---|---|---|---|
| `regime` | `old` or `new` | auto-compare | India only. Leave blank to get a comparison of both. |
| `age` | Number | `null` | Provide if 60+ (senior citizen) or 80+ (super senior). Affects deduction limits and tax slabs. |
| `residential_status` | Text | `resident` | Use `non_resident` or `not_ordinarily_resident` if you are an NRI. |
| `entity_type` | Text | `individual` | Use `business` for company or firm tax analysis. |
| `format` | `json` / `excel` / `csv` | `json` | Output format for the response. |

---

### Scenario 1 — Salaried Employee

The most common use case. Works for anyone who receives a salary from an employer.

**What to upload:**

| Document | Where to Get It | Why Needed |
|---|---|---|
| **Form 16** (recommended) | From your employer's HR or payroll portal | Single document covering all salary income, allowances, TDS deducted, and deductions declared to employer. Part A + Part B. |
| **OR: Monthly salary slips** (all 12 months) | HR portal / email | If Form 16 is not available. Upload all months for the full year. |

**What the agent returns:**

- Total gross salary and taxable salary after standard deduction
- HRA exemption calculated (if you pay rent)
- Old regime vs new regime comparison with exact numbers — agent recommends the better option
- TDS your employer has already deducted
- Any remaining tax you need to pay (self-assessment tax)
- Any refund you are entitled to
- Which ITR form to file (ITR-1 or ITR-2)
- Filing deadline

**Example:**

> Rahul earns ₹12,00,000 annually, lives in a rented flat in Mumbai, and has Form 16 from his employer. He uploads Form 16. The agent calculates his exact tax under both regimes, finds that the old regime saves him ₹18,000 due to HRA exemption and 80C investments, and tells him he is owed a ₹4,200 refund because his employer over-deducted TDS.

---

### Scenario 2 — Stock Market Trader

For anyone who buys and sells listed equity shares, equity mutual funds, or participates in F&O trading.

**What to upload:**

| Document | Where to Get It | Why Needed |
|---|---|---|
| **Broker P&L Report** | Zerodha: Console → Reports → P&L · Groww: Reports → P&L Statement · Upstox: Reports → P&L · Angel One: Reports → Net Position | Contains all buy/sell transactions with dates, quantities, prices, and gain/loss. Required to calculate STCG and LTCG. |
| **Form 16** (if salaried) | Employer | To combine salary and trading income for total tax calculation. |
| **Contract Notes** (optional) | From broker for each trade | Detailed proof for audit purposes. |

**What the agent returns:**

- Short-term capital gains (STCG) taxed at 20% — equity held less than 12 months
- Long-term capital gains (LTCG) taxed at 12.5% — equity held more than 12 months
- ₹1,25,000 LTCG exemption correctly applied
- F&O trades classified as business income (not capital gains) — different tax treatment
- Combined income from salary + trading
- Whether you need ITR-2 (capital gains) or ITR-3 (F&O/business)
- Advance tax schedule if trading profits are significant

**Example:**

> Priya made ₹85,000 profit on equity trades held less than a year (STCG) and ₹1,80,000 profit on equity held more than a year (LTCG). The agent calculates: STCG tax = ₹17,000 (20%), LTCG = ₹1,80,000 − ₹1,25,000 exemption = ₹55,000 taxable at 12.5% = ₹6,875. Total capital gains tax = ₹23,875.

---

### Scenario 3 — Crypto Investor or Trader

For anyone who has bought, sold, swapped, staked, mined, or received crypto airdrops.

**What to upload:**

| Exchange | How to Export | File Format |
|---|---|---|
| **WazirX** | Account → Transaction History → Export CSV | CSV |
| **CoinDCX** | Portfolio → Download Statement | CSV |
| **Binance** | Orders → Trade History → Export | CSV |
| **CoinSwitch** | Portfolio → Tax Report → Download | CSV / PDF |
| **ZebPay** | Account → Statements → Download | CSV |
| **Mudrex** | Reports → Transaction History | CSV |
| **Coinbase** | Taxes → Download Report | CSV |
| **MetaMask / Hardware Wallets** | Export transaction history via Etherscan or wallet export | CSV |

Upload as many exchange files as you have. If you traded on 3 exchanges, upload all 3.

**What the agent returns:**

- Total crypto gains and losses across all exchanges and wallets
- 30% flat tax on every taxable event (India) — no deductions except cost of acquisition
- 1% TDS already deducted by exchanges — reconciled against actual liability
- Separate calculation for:
  - Sell transactions (30% tax)
  - Crypto-to-crypto swaps (each swap is a taxable event)
  - Staking rewards (taxable as income at 30% when received)
  - Airdrops (taxable as income at fair market value on receipt date)
  - Mining income (30% on market value at time of receipt)
  - NFT sales (treated as VDA, 30% applies)
  - DeFi yields (taxable as income)
- Compliance warning if losses are incorrectly set off against other income (not allowed in India)
- Whether 1% TDS was correctly applied by the exchange
- Crypto tax breakdown as part of total ITR filing

**Important India-specific rules the agent flags:**

> - Crypto losses **cannot** be set off against salary, business, or any other income
> - Crypto losses from Bitcoin **cannot** be set off against Ethereum gains
> - Crypto losses **cannot** be carried forward to next year
> - Each crypto-to-crypto swap is a taxable event — not just fiat conversions
> - Gifts of crypto above ₹50,000 are taxable in the hands of the receiver

**Example:**

> Arjun sold Bitcoin for ₹4,00,000 profit, lost ₹80,000 on Dogecoin, earned ₹15,000 in staking rewards, and received an airdrop worth ₹8,000. The agent calculates: ₹4,00,000 + ₹15,000 + ₹8,000 = ₹4,23,000 taxable at 30% = ₹1,26,900 crypto tax. The ₹80,000 Dogecoin loss cannot be deducted. TDS already paid by exchange (1%) is reconciled.

---

### Scenario 4 — Business Owner or Freelancer

For self-employed individuals, consultants, small business owners, and gig workers.

**What to upload:**

| Document | Where to Get It | Why Needed |
|---|---|---|
| **Bank statements** (12 months) | Your bank's net banking portal — download PDF | Shows all business receipts and payments |
| **GST returns** (GSTR-1, GSTR-3B) | GST portal (gstin.gov.in) | Revenue reconciliation, GST compliance check |
| **Invoices summary / P&L statement** | Your accounting software (Zoho, Tally, QuickBooks) | Net profit for tax calculation |
| **Expense receipts or list** | Your records | Allowable business deductions |
| **Form 26AS / AIS** | Income Tax portal (incometax.gov.in) → AIS | Shows all TDS deducted by clients |

**What the agent returns:**

- Gross business income / turnover
- Whether presumptive taxation (44AD for business / 44ADA for professionals) saves more tax
- Allowable business expense deductions
- Net taxable business profit
- GST compliance status and any mismatches
- Advance tax schedule (mandatory if tax > ₹10,000)
- Whether audit is required (turnover > ₹1 Cr for business / ₹50L for professionals)
- ITR-3 or ITR-4 recommendation

---

### Scenario 5 — Property Sale

For anyone who has sold a residential property, commercial property, or plot of land.

**What to upload:**

| Document | Why Needed |
|---|---|
| **Sale deed** (registration document) | Sale price and date of sale |
| **Original purchase deed** | Purchase price and date of purchase — determines short term vs long term |
| **Home loan statement** (if loan was taken) | Section 24(b) interest deduction for let-out property |
| **Improvement cost receipts** (renovation bills) | Added to cost of acquisition, reduces taxable gain |
| **Stamp duty receipts** | Part of acquisition cost |

**What the agent returns:**

- Whether gain is short-term (held < 24 months) or long-term (held > 24 months)
- Exact capital gain amount
- Tax liability: slab rate for STCG, 12.5% for LTCG (without indexation, post Budget 2024)
- Section 54 exemption — if you are reinvesting in another residential property within 2 years
- Section 54EC exemption — if you invest in specified bonds (NHAI/REC) within 6 months, saves up to ₹50L tax
- Section 54F — if you sell a non-residential asset and buy a house
- TDS implication — buyer must deduct 1% TDS if property value > ₹50L

---

### Scenario 6 — NRI or Foreign Income

For Non-Resident Indians, people with dual income (India + abroad), or anyone with foreign assets.

**What to upload:**

| Document | Why Needed |
|---|---|
| **Foreign payslips / employer letter** | Foreign salary income |
| **Foreign bank statements** | Foreign income and assets |
| **Indian income documents** (salary, rent, dividends) | India-sourced income — taxable for NRIs too |
| **DTAA details** (treaty country) | Double Taxation Avoidance Agreement benefit |
| **Form 67** | Foreign tax credit claim |
| **Visa / travel records** (optional) | Helps determine residential status (182-day rule) |

**What the agent returns:**

- Residential status determination: Resident / NRI / RNOR (Not Ordinarily Resident)
- What income is taxable in India for your status
- DTAA benefit calculation — how much foreign tax you already paid can be credited
- Schedule FA (Foreign Assets) disclosure requirement
- FBAR / FATCA obligation if also a US person
- Special NRI tax rates on certain income types

---

### Scenario 7 — Complete Analysis (All Documents)

The most accurate analysis happens when you upload everything together. The agent cross-references all documents, reconciles TDS from multiple sources, and gives a single unified tax picture.

**Upload everything:**

```
📄 Form 16                         Salary + employer TDS
📄 Broker P&L (Zerodha / Groww)    Stock trading gains/losses
📄 Crypto CSV (WazirX / Binance)   Crypto gains + TDS
📄 Bank statement (12 months)      FD interest, savings interest, credits
📄 Investment proofs               PPF, ELSS, LIC, NPS receipts
📄 Home loan statement             Section 24(b) interest deduction
📄 Rent receipts                   HRA exemption proof
📄 Form 26AS / AIS                 Full TDS reconciliation
```

**Complete picture the agent delivers:**

| Section | What You Get |
|---|---|
| **Total Income** | Salary + trading gains + crypto income + interest + dividends — everything combined |
| **All Deductions** | 80C investments, 80D insurance, HRA, home loan interest, NPS — every applicable deduction found |
| **Regime Comparison** | Side-by-side: old regime total tax vs new regime total tax. Agent recommends the better one with exact savings. |
| **Tax Slab Breakdown** | Each rupee of income mapped to its exact tax rate and slab |
| **TDS Reconciliation** | TDS from employer + broker + bank + crypto exchange — all summed and matched against liability |
| **Crypto Audit** | Every transaction verified, 1% TDS checked, illegal loss set-off flagged |
| **Refund or Due** | Exact amount of refund you will receive OR additional tax you must pay |
| **Audit Findings** | All discrepancies, missing documents, under-reported income, over-claimed deductions — with severity ratings |
| **Optimization** | Unused 80C capacity, better regime choice, advance tax schedule, investment timing — every saving opportunity |
| **ITR Form** | Exact form to file: ITR-1, ITR-2, or ITR-3 — with explanation of why |
| **Filing Deadline** | Exact deadline for your case |
| **Downloadable Report** | Excel workbook with 6 sheets or CSV |

---

## What the Agent Returns

Every response from the `/analyze` endpoint contains:

```json
{
  "success": true,
  "analysis_id": "uuid",
  "processing_time_ms": 4200,
  "data": {

    "country": "India",
    "tax_year": "2024-25",
    "currency": "INR",

    "income": {
      "gross_salary": 1200000,
      "interest_income": 18000,
      "other_income": null,
      "total_gross_income": 1218000,
      "sources": [...]
    },

    "capital_gains": {
      "equity_stcg": 85000,
      "equity_ltcg": 180000,
      "total_short_term": 85000,
      "total_long_term": 180000,
      "transactions": [...]
    },

    "crypto": {
      "net_gain_loss": 423000,
      "staking_income": 15000,
      "airdrop_income": 8000,
      "total_tds_deducted": 4000,
      "tax_liability": 126900,
      "transactions": [...]
    },

    "deductions": {
      "section_80c": 150000,
      "section_80d": 25000,
      "hra_exemption": 144000,
      "standard_deduction": 75000,
      "total_deductions": 394000,
      "items": [...]
    },

    "tax_calculation": {
      "gross_income": 1218000,
      "total_deductions": 394000,
      "taxable_income": 824000,
      "basic_tax": 66200,
      "surcharge": 0,
      "cess": 2648,
      "crypto_tax": 126900,
      "capital_gains_tax": 23875,
      "total_tax_liability": 219623,
      "tds_already_paid": 215000,
      "self_assessment_tax_due": 4623,
      "refund_due": 0,
      "effective_tax_rate": 18.03,
      "regime_used": "old",
      "regime_comparison": {
        "old_regime_tax": 219623,
        "new_regime_tax": 238450,
        "recommended": "old",
        "savings": 18827
      },
      "slab_breakdown": [...]
    },

    "audit": {
      "compliance_score": 82,
      "critical_issues": 0,
      "high_issues": 1,
      "medium_issues": 3,
      "findings": [
        {
          "severity": "high",
          "category": "compliance",
          "finding": "Crypto loss of ₹80,000 on Dogecoin cannot be set off against any income under Section 115BBH.",
          "recommendation": "Remove this loss set-off from your ITR. File correctly to avoid penalty.",
          "potential_impact": 24000
        },
        {
          "severity": "medium",
          "category": "missing_document",
          "finding": "No Form 26AS uploaded. TDS figures are taken from Form 16 only. Mismatch risk is high.",
          "recommendation": "Download Form 26AS from incometax.gov.in and re-run analysis for accurate TDS reconciliation.",
          "potential_impact": null
        }
      ]
    },

    "optimization": {
      "total_potential_savings": 34500,
      "suggestions": [
        {
          "priority": "high",
          "category": "deduction",
          "title": "Unutilised 80C Limit",
          "description": "Your 80C deduction is ₹1,10,000 against the maximum ₹1,50,000. You have ₹40,000 of capacity left.",
          "estimated_savings": 12000,
          "action_required": "Invest ₹40,000 in ELSS, PPF, or 5-year tax saver FD before March 31.",
          "deadline": "2025-03-31"
        },
        {
          "priority": "high",
          "category": "deduction",
          "title": "NPS Additional Deduction Not Claimed",
          "description": "Section 80CCD(1B) allows ₹50,000 additional NPS deduction over and above 80C limit.",
          "estimated_savings": 15000,
          "action_required": "Open NPS account and contribute ₹50,000 before March 31.",
          "deadline": "2025-03-31"
        }
      ]
    },

    "filing": {
      "recommended_form": "ITR-2",
      "filing_deadline": "July 31, 2025",
      "filing_mode": "Online via incometax.gov.in",
      "special_notes": [
        "Schedule CG required for capital gains from equity and mutual funds.",
        "Schedule VDA required for all crypto transactions.",
        "Disclose all foreign assets in Schedule FA if any."
      ]
    },

    "warnings": [
      "Crypto losses cannot be set off against any income — verify before filing.",
      "Ensure all crypto exchange 1% TDS is reflected in Form 26AS."
    ]
  }
}
```

---

## API Reference

### GET /health

```bash
curl https://taxation-agent.onrender.com/health
```

```json
{"status": "ok", "model": "claude-sonnet-4-6", "version": "1.0.0", "supported_countries": 8}
```

---

### GET /countries

Lists all supported countries with their tax details.

```bash
curl https://taxation-agent.onrender.com/countries
```

---

### POST /analyze

The main endpoint. Upload documents and get your tax analysis.

**Method:** `POST`
**Content-Type:** `multipart/form-data`

**Form Fields:**

| Field | Type | Required | Description |
|---|---|---|---|
| `files` | File(s) | Yes | One or more documents. Supported: PDF, PNG, JPG, JPEG, WEBP, TIFF, CSV, XLSX, TXT |
| `country` | String | Yes | Country name: `india`, `usa`, `uk`, `australia`, `singapore`, `uae`, `canada`, `germany` |
| `tax_year` | String | Yes | Tax year: `2024-25` (India/UK/AU) or `2024` (USA/Canada/Germany) |
| `entity_type` | String | No | `individual` (default) or `business` |
| `regime` | String | No | India only: `old` or `new`. Leave blank for auto-comparison. |
| `age` | Integer | No | Taxpayer age. Important for 60+ (senior) and 80+ (super senior) rules. |
| `residential_status` | String | No | `resident` (default), `non_resident`, `not_ordinarily_resident` |

**Query Parameters:**

| Parameter | Values | Default | Description |
|---|---|---|---|
| `format` | `json` \| `excel` \| `csv` | `json` | Output format |

---

**Example 1 — India salaried employee, JSON response**

```bash
curl -X POST "https://taxation-agent.onrender.com/analyze?format=json" \
  -F "country=india" \
  -F "tax_year=2024-25" \
  -F "regime=old" \
  -F "age=32" \
  -F "files=@form16.pdf" \
  -F "files=@bank_statement.pdf"
```

---

**Example 2 — India crypto + trading, Excel download**

```bash
curl -X POST "https://taxation-agent.onrender.com/analyze?format=excel" \
  -F "country=india" \
  -F "tax_year=2024-25" \
  -F "files=@form16.pdf" \
  -F "files=@zerodha_pnl.pdf" \
  -F "files=@wazirx_transactions.csv" \
  -F "files=@coindcx_report.csv" \
  -o tax_report.xlsx
```

---

**Example 3 — USA, CSV download**

```bash
curl -X POST "https://taxation-agent.onrender.com/analyze?format=csv" \
  -F "country=usa" \
  -F "tax_year=2024" \
  -F "files=@w2_form.pdf" \
  -F "files=@coinbase_report.csv" \
  -o tax_report.csv
```

---

## Output Formats

| Format | Request | What You Get |
|---|---|---|
| `json` | `?format=json` (default) | Full structured JSON response — ideal for application integrations |
| `excel` | `?format=excel` | Formatted `.xlsx` workbook with 6 sheets (see below) — ideal for accountants and finance teams |
| `csv` | `?format=csv` | Flat `.csv` file with all sections — ideal for further data processing |

**Excel Workbook — 6 Sheets:**

| Sheet | Contents |
|---|---|
| **Tax Summary** | Income overview, complete tax calculation, regime comparison, filing information |
| **Audit Findings** | All compliance issues with severity, category, finding, recommendation, and financial impact |
| **Tax Optimization** | All saving suggestions sorted by priority with estimated savings and deadlines |
| **Capital Gains** | Every stock/MF/property transaction with buy date, sell date, gain/loss, tax rate, tax amount |
| **Crypto Transactions** | Every crypto trade with type, asset, quantity, value, gain/loss, and TDS |
| **Deductions** | All deductions with section, amount claimed, maximum allowed, and eligible amount |

---

## MCP Integration

This agent is available as an MCP tool, allowing AI assistants like Claude Desktop, Cursor, and Windsurf to invoke tax analysis directly during a conversation.

### Connect via Remote URL

Add the following to your MCP client configuration file:

**Claude Desktop** — `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "taxation-agent": {
      "url": "https://taxation-agent.onrender.com/sse"
    }
  }
}
```

**Cursor** — `.cursor/mcp.json`

```json
{
  "mcpServers": {
    "taxation-agent": {
      "url": "https://taxation-agent.onrender.com/sse"
    }
  }
}
```

Restart your client. You can then say:
> *"Analyze my Form 16 and tell me how much tax I owe"*
> *"What is my crypto tax liability for FY 2024-25?"*
> *"Compare old vs new regime for my income situation"*
> *"Find all deductions I have not claimed"*

**Exposed MCP Tools:**

| Tool | Description |
|---|---|
| `analyze_tax_document` | Full tax analysis from a base64-encoded document |
| `list_supported_countries` | Returns all supported countries and their tax regimes |

---

## A2A Integration

This agent implements the [Google Agent-to-Agent (A2A) Protocol](https://google.github.io/A2A). Other AI agents can discover, connect, and delegate tax analysis tasks to this agent programmatically.

**Discovery:** `GET /.well-known/agent.json`
**Task execution:** `POST /a2a`

**A2A Request — Send multiple documents with country context:**

```json
{
  "jsonrpc": "2.0",
  "method": "tasks/send",
  "id": "1",
  "params": {
    "id": "task-001",
    "message": {
      "role": "user",
      "parts": [
        {
          "type": "file",
          "file": {
            "name": "form16.pdf",
            "mimeType": "application/pdf",
            "bytes": "<base64-encoded-content>"
          }
        },
        {
          "type": "file",
          "file": {
            "name": "crypto_report.csv",
            "mimeType": "text/csv",
            "bytes": "<base64-encoded-content>"
          }
        },
        {
          "type": "text",
          "text": "country=india tax_year=2024-25"
        }
      ]
    }
  }
}
```

**A2A Response:** Full `TaxAnalysisResult` object inside the artifacts array.

---

## Local Development

### Prerequisites

- Python 3.11 or higher
- Anthropic API key **or** Google Gemini API key

### Setup

```bash
# 1. Navigate to the agent folder
cd agents/taxation-agent

# 2. Create virtual environment with Python 3.11
python3.11 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Upgrade pip and install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env — add your API key
```

### Run

```bash
python main.py
# Starts on http://localhost:8000
# Hot reload enabled in development mode
```

### Test

```bash
# Health check
curl http://localhost:8000/health

# List supported countries
curl http://localhost:8000/countries

# Analyze a single document
curl -X POST "http://localhost:8000/analyze?format=json" \
  -F "country=india" \
  -F "tax_year=2024-25" \
  -F "files=@/path/to/your/form16.pdf" | python3 -m json.tool

# Download Excel report
curl -X POST "http://localhost:8000/analyze?format=excel" \
  -F "country=india" \
  -F "tax_year=2024-25" \
  -F "files=@/path/to/form16.pdf" \
  -F "files=@/path/to/crypto_report.csv" \
  -o my_tax_report.xlsx
```

### Run with Docker

```bash
docker compose up --build
# Agent available at http://localhost:8000
```

---

## Environment Variables

```env
# ── AI Provider ────────────────────────────────────────────────────────────────
AI_PROVIDER=anthropic             # anthropic | gemini

# ── Anthropic Claude (if AI_PROVIDER=anthropic) ────────────────────────────────
ANTHROPIC_API_KEY=sk-ant-api03-xxxxxxxxxxxx
CLAUDE_MODEL=claude-sonnet-4-6

# ── Google Gemini (if AI_PROVIDER=gemini) ──────────────────────────────────────
GEMINI_API_KEY=AIzaSyxxxxxxxxxxxx
GEMINI_MODEL=gemini-1.5-pro

# ── App ────────────────────────────────────────────────────────────────────────
APP_ENV=development
MAX_FILE_SIZE_MB=20
MAX_FILES_PER_REQUEST=10
PORT=8000
HOST=0.0.0.0
```

| Variable | Required | Default | Description |
|---|---|---|---|
| `AI_PROVIDER` | Yes | `anthropic` | `anthropic` or `gemini` |
| `ANTHROPIC_API_KEY` | If using Claude | — | Anthropic API key |
| `CLAUDE_MODEL` | No | `claude-sonnet-4-6` | Claude model ID |
| `GEMINI_API_KEY` | If using Gemini | — | Google Gemini API key |
| `GEMINI_MODEL` | No | `gemini-1.5-pro` | Gemini model ID |
| `MAX_FILE_SIZE_MB` | No | `20` | Maximum size per uploaded file |
| `MAX_FILES_PER_REQUEST` | No | `10` | Maximum number of files in one request |
| `APP_ENV` | No | `development` | `development` enables hot reload |

---

## Deployment

### Render

1. Push code to a GitHub repository
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect repository — Render auto-detects the Dockerfile
4. Set environment variables under Settings → Environment:
   - `AI_PROVIDER` = `anthropic`
   - `ANTHROPIC_API_KEY` = your key
5. Deploy

> **Free tier note:** Render free tier spins down after 15 minutes of inactivity. First request after sleep may take up to 30 seconds. Use a paid plan for production.

### Railway

```bash
npm install -g @railway/cli
railway login && railway init && railway up
railway variables set AI_PROVIDER=anthropic
railway variables set ANTHROPIC_API_KEY=sk-ant-...
```

### Fly.io

```bash
fly launch
fly secrets set AI_PROVIDER=anthropic ANTHROPIC_API_KEY=sk-ant-...
fly deploy
```

---

## Project Structure

```
taxation-agent/
├── main.py                    # FastAPI app — all routes, A2A, MCP mount
├── agent.py                   # Core AI agent — document extraction + tax analysis
├── models.py                  # Pydantic models — all data structures
├── prompts.py                 # AI prompts — document extraction, tax analysis, crypto
├── exports.py                 # Excel (6 sheets) and CSV report generation
├── utils.py                   # File processing — PDF→image, CSV reader, validation
├── tax_rules/
│   ├── __init__.py
│   ├── india.py               # India tax rules — slabs, deductions, crypto, ITR forms
│   ├── usa.py                 # USA tax rules — federal brackets, crypto, forms
│   └── global_rules.py        # UK, Australia, Singapore, UAE, Canada, Germany + country router
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env.example
```

---

## Tax Rules Coverage

### India (Primary)

| Area | Coverage |
|---|---|
| Income Tax Slabs | Old regime and New regime (FY 2024-25 rates) |
| Standard Deduction | ₹50,000 (old) / ₹75,000 (new) |
| Section 87A Rebate | ₹5L limit (old) / ₹7L limit (new) |
| Section 80C | All 15+ instruments — EPF, PPF, ELSS, LIC, NSC, home loan principal, tuition fees |
| Section 80D | Medical insurance — self, family, parents, senior citizen limits |
| Section 80E | Education loan interest (8 years, no limit) |
| Section 80G | Donations (50%/100% depending on organization) |
| Section 80TTA / 80TTB | Savings account interest (regular / senior citizen) |
| HRA Exemption | Three-part calculation — metro vs non-metro |
| Home Loan — Section 24(b) | ₹2L limit (self-occupied), unlimited (let-out) |
| NPS — 80CCD(1B) | Additional ₹50,000 deduction (both regimes) |
| Capital Gains — Equity | STCG 20%, LTCG 12.5%, ₹1.25L exemption (Budget 2024 rates) |
| Capital Gains — Property | LTCG 12.5% without indexation (Budget 2024) |
| Capital Gains — Gold | LTCG 12.5% after 36 months |
| Capital Gains — Debt MF | Slab rate (post Apr 2023 change) |
| Crypto / VDA | 30% flat + 4% cess, no loss set-off, 1% TDS, staking/airdrops/mining |
| GST | Rates, ITC, crypto exchange 18% GST on fees |
| TDS | All major sections — 192, 194A, 194I, 194J, 194IA, 194S |
| ITR Forms | ITR-1 through ITR-4 — which to file and why |
| Advance Tax | Schedule and percentages |
| Presumptive Tax | 44AD (business), 44ADA (professionals) |
| Surcharge | All slabs — 50L, 1Cr, 2Cr |
| Penalties | Late filing, under-reporting, misreporting, foreign asset non-disclosure |

---

## Error Handling

All errors return a consistent JSON structure:

```json
{
  "success": false,
  "analysis_id": "uuid",
  "error": "Description of what went wrong",
  "processing_time_ms": 210
}
```

**Common errors:**

| Situation | HTTP Status | Error |
|---|---|---|
| Unsupported file type | `422` | `File type '.docx' not supported` |
| File too large | `422` | `File too large. Maximum: 20 MB` |
| Too many files | `422` | `Max 10 files per request` |
| Missing API key | `500` | `ANTHROPIC_API_KEY is not set` |
| Corrupted or unreadable file | `500` | `Processing failed: ...` |

**A2A errors follow JSON-RPC 2.0 format:**

| Code | Meaning |
|---|---|
| `-32700` | Parse error — invalid JSON in request body |
| `-32601` | Method not supported |
| `-32602` | Invalid params — missing file or bad base64 |
| `-32603` | Internal error — AI processing failed |

---

## Supported File Formats

| Format | Extension | Notes |
|---|---|---|
| PDF | `.pdf` | Multi-page supported. Up to 5 pages processed per document. |
| PNG | `.png` | |
| JPEG | `.jpg`, `.jpeg` | |
| WebP | `.webp` | |
| TIFF | `.tiff` | |
| CSV | `.csv` | Ideal for crypto exchange exports and bank statement exports |
| Excel | `.xlsx`, `.xls` | Broker P&L exports, mutual fund statements |
| Text | `.txt` | Plain text transaction logs |

**Limits:**
- Maximum file size: 20 MB per file
- Maximum files per request: 10 files
- Recommended: Upload all documents for the same tax year in one request for the most accurate cross-referenced analysis
