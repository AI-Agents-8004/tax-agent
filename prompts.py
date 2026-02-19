DOCUMENT_EXTRACTION_PROMPT = """You are an expert financial document analyst. Extract ALL financial data from this document.

Return ONLY a valid JSON object with no markdown or explanation. Use null for missing fields.

{
    "document_type_detected": "salary_slip|form_16|bank_statement|trading_report|crypto_report|investment_proof|property_document|business_statement|mutual_fund_statement|gst_return|itr_form|tax_notice|other",
    "period": "month/year or date range this document covers",
    "currency": "3-letter currency code",
    "employer_or_institution": "name of employer, bank, broker, or exchange",

    "income_items": [
        {
            "type": "salary|bonus|incentive|allowance|dividend|interest|rental|business|freelance|other",
            "description": "description",
            "amount": 0.0,
            "period": "monthly|annual|one-time",
            "tds_deducted": 0.0
        }
    ],

    "salary_details": {
        "basic_salary": null,
        "hra": null,
        "lta": null,
        "special_allowance": null,
        "gross_salary": null,
        "standard_deduction": null,
        "net_taxable_salary": null,
        "tds_deducted": null,
        "pf_deducted": null,
        "professional_tax": null,
        "form_16_part_a": null,
        "form_16_part_b": null
    },

    "capital_gains_transactions": [
        {
            "asset_type": "equity|mutual_fund|property|gold|bonds|crypto|other",
            "asset_name": null,
            "isin": null,
            "quantity": null,
            "purchase_date": null,
            "sale_date": null,
            "purchase_price": null,
            "sale_price": null,
            "gain_loss": null,
            "holding_period_days": null,
            "gain_type": "short_term|long_term"
        }
    ],

    "crypto_transactions": [
        {
            "date": null,
            "type": "buy|sell|swap|transfer|mining|staking|airdrop|nft_sale|defi_yield|gift|other",
            "asset": null,
            "quantity": null,
            "price": null,
            "value_in_local_currency": null,
            "fee": null,
            "exchange": null,
            "txn_id": null
        }
    ],

    "investment_proofs": [
        {
            "section": "80C|80D|80E|80G|80TTA|NPS|other",
            "instrument": "description of investment",
            "amount": null,
            "date": null
        }
    ],

    "bank_summary": {
        "opening_balance": null,
        "closing_balance": null,
        "total_credits": null,
        "total_debits": null,
        "interest_earned": null,
        "tds_on_interest": null
    },

    "business_income": {
        "gross_turnover": null,
        "gross_profit": null,
        "net_profit": null,
        "expenses": []
    },

    "tax_paid": {
        "tds_total": null,
        "advance_tax": null,
        "self_assessment_tax": null,
        "total_tax_paid": null
    },

    "property_details": {
        "property_type": null,
        "purchase_value": null,
        "sale_value": null,
        "purchase_date": null,
        "sale_date": null,
        "stamp_duty": null,
        "improvement_cost": null,
        "loan_taken": null,
        "rental_income": null
    },

    "raw_notes": "Any important information from the document not captured above"
}
"""

TAX_ANALYSIS_PROMPT = """You are a senior tax consultant and chartered accountant. You have deep expertise in taxation across multiple jurisdictions.

COUNTRY: {country}
TAX YEAR: {tax_year}
ENTITY TYPE: {entity_type}
ADDITIONAL INFO: {additional_info}

APPLICABLE TAX RULES:
{tax_rules}

EXTRACTED FINANCIAL DATA FROM UPLOADED DOCUMENTS:
{extracted_data}

Perform a comprehensive tax analysis. Return ONLY a valid JSON object with no markdown or explanation.

{{
    "country": "{country}",
    "country_code": "{country_code}",
    "tax_year": "{tax_year}",
    "entity_type": "{entity_type}",
    "currency": "currency code",
    "raw_summary": "2-3 sentence executive summary of the tax situation",

    "income": {{
        "gross_salary": null,
        "business_income": null,
        "freelance_income": null,
        "rental_income": null,
        "interest_income": null,
        "dividend_income": null,
        "other_income": null,
        "total_gross_income": 0.0,
        "sources": [
            {{
                "type": "type",
                "description": "description",
                "amount": 0.0,
                "currency": "currency",
                "tds_deducted": null
            }}
        ]
    }},

    "capital_gains": {{
        "equity_stcg": null,
        "equity_ltcg": null,
        "mf_stcg": null,
        "mf_ltcg": null,
        "property_gains": null,
        "gold_gains": null,
        "other_gains": null,
        "total_short_term": 0.0,
        "total_long_term": 0.0,
        "transactions": []
    }},

    "crypto": {{
        "total_buy_value": null,
        "total_sell_value": null,
        "total_gains": null,
        "total_losses": null,
        "net_gain_loss": null,
        "mining_income": null,
        "staking_income": null,
        "airdrop_income": null,
        "nft_gains": null,
        "total_tds_deducted": null,
        "tax_liability": null,
        "exchanges_used": [],
        "accounting_method": null,
        "transactions": []
    }},

    "deductions": {{
        "section_80c": null,
        "section_80d": null,
        "section_80e": null,
        "section_80g": null,
        "section_80tta": null,
        "hra_exemption": null,
        "lta_exemption": null,
        "standard_deduction": null,
        "home_loan_interest": null,
        "nps_additional": null,
        "other_deductions": null,
        "total_deductions": 0.0,
        "items": [
            {{
                "section": "section",
                "description": "description",
                "amount_claimed": 0.0,
                "max_allowed": null,
                "eligible_amount": null,
                "notes": null
            }}
        ]
    }},

    "tax_calculation": {{
        "gross_income": 0.0,
        "total_deductions": 0.0,
        "taxable_income": 0.0,
        "basic_tax": 0.0,
        "surcharge": 0.0,
        "cess": 0.0,
        "total_tax_liability": 0.0,
        "tds_already_paid": 0.0,
        "advance_tax_paid": 0.0,
        "self_assessment_tax_due": 0.0,
        "refund_due": 0.0,
        "effective_tax_rate": 0.0,
        "crypto_tax": null,
        "capital_gains_tax": null,
        "regime_used": null,
        "regime_comparison": null,
        "slab_breakdown": [
            {{
                "slab": "income range",
                "rate": 0.0,
                "income_in_slab": 0.0,
                "tax": 0.0
            }}
        ]
    }},

    "audit": {{
        "compliance_score": 0,
        "critical_issues": 0,
        "high_issues": 0,
        "medium_issues": 0,
        "summary": "audit summary",
        "findings": [
            {{
                "severity": "critical|high|medium|low|info",
                "category": "mismatch|missing_document|under_reported|over_claimed|compliance|opportunity",
                "finding": "description of finding",
                "recommendation": "what to do",
                "potential_impact": null
            }}
        ]
    }},

    "optimization": {{
        "total_potential_savings": 0.0,
        "suggestions": [
            {{
                "priority": "high|medium|low",
                "category": "deduction|exemption|regime|timing|investment|restructuring",
                "title": "short title",
                "description": "detailed explanation",
                "estimated_savings": null,
                "action_required": "what action to take",
                "deadline": null
            }}
        ]
    }},

    "filing": {{
        "recommended_form": null,
        "filing_deadline": null,
        "filing_mode": null,
        "jurisdiction": null,
        "special_notes": []
    }},

    "warnings": ["list of important warnings or caveats"]
}}

ANALYSIS GUIDELINES:
1. Calculate tax accurately using the provided tax rules for {country}
2. For India: Compare old vs new regime and recommend the better one
3. For crypto: Apply country-specific crypto tax rules strictly
4. Audit findings: Flag ALL discrepancies, missing documents, potential issues
5. Optimization: Suggest ALL legal tax-saving opportunities
6. Be specific with numbers — calculate actual savings, not vague estimates
7. Consider all documents together holistically
8. Flag if any document appears inconsistent with others
9. Compliance score: 100 = fully compliant, 0 = major issues
"""

CRYPTO_CSV_EXTRACTION_PROMPT = """You are a crypto tax specialist. Analyze this crypto transaction data (CSV/text format).

Extract all transactions and return ONLY valid JSON with no markdown:

{
    "exchange_or_wallet": "exchange name",
    "total_transactions": 0,
    "date_range": {"from": null, "to": null},
    "assets_traded": ["list of crypto assets"],
    "transactions": [
        {
            "date": "YYYY-MM-DD",
            "type": "buy|sell|swap|transfer|mining|staking|airdrop|nft_sale|defi_yield|gift|other",
            "asset": "asset symbol",
            "quantity": 0.0,
            "price_usd": null,
            "price_inr": null,
            "total_value": null,
            "fee": null,
            "fee_currency": null,
            "exchange": null,
            "notes": null
        }
    ],
    "summary": {
        "total_buys": 0.0,
        "total_sells": 0.0,
        "total_fees": 0.0,
        "unique_assets": 0,
        "taxable_events_count": 0
    }
}

Rules:
- Mark transfers between own wallets as "transfer" (non-taxable)
- Identify mining, staking, airdrops separately
- Convert all amounts to numbers (no currency symbols)
- If price is missing, note it — it must be determined for tax calculation
"""
