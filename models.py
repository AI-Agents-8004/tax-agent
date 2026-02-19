from pydantic import BaseModel
from typing import Optional, List, Dict, Any


# ── Input Models ───────────────────────────────────────────────────────────────

class DocumentInfo(BaseModel):
    filename: str
    document_type: str        # salary_slip | form_16 | bank_statement | trading_report |
                              # crypto_report | investment_proof | property_document |
                              # business_statement | mutual_fund_statement | gst_return |
                              # itr_form | tax_notice | auto
    pages: int = 1


# ── Financial Data Models ──────────────────────────────────────────────────────

class IncomeSource(BaseModel):
    type: str                 # salary | business | freelance | rental | interest |
                              # dividend | capital_gains | crypto | pension | other
    description: str
    amount: float
    currency: str = "INR"
    period: Optional[str] = None
    employer_or_source: Optional[str] = None
    tds_deducted: Optional[float] = None


class CapitalGain(BaseModel):
    asset_type: str           # equity | mutual_fund | property | gold | bonds | other
    asset_name: Optional[str] = None
    isin: Optional[str] = None
    quantity: Optional[float] = None
    purchase_date: Optional[str] = None
    sale_date: Optional[str] = None
    purchase_price: Optional[float] = None
    sale_price: Optional[float] = None
    cost_of_acquisition: Optional[float] = None
    indexed_cost: Optional[float] = None
    gain_loss: Optional[float] = None
    gain_type: Optional[str] = None  # short_term | long_term
    applicable_tax_rate: Optional[float] = None
    tax_liability: Optional[float] = None
    exemption_claimed: Optional[float] = None
    exemption_section: Optional[str] = None  # 54, 54F, 54EC etc.


class CryptoTransaction(BaseModel):
    date: Optional[str] = None
    type: str                 # buy | sell | swap | transfer | mining | staking |
                              # airdrop | hard_fork | nft_sale | defi_yield | gift | other
    asset: Optional[str] = None
    quantity: Optional[float] = None
    price_inr: Optional[float] = None
    price_usd: Optional[float] = None
    cost_basis: Optional[float] = None
    proceeds: Optional[float] = None
    gain_loss: Optional[float] = None
    tds_applicable: Optional[bool] = None
    tds_amount: Optional[float] = None
    exchange: Optional[str] = None
    taxable: Optional[bool] = None
    notes: Optional[str] = None


class Deduction(BaseModel):
    section: str              # 80C | 80D | 80E | 80G | 80TTA | HRA | LTA | 24b | etc.
    description: str
    amount_claimed: float
    max_allowed: Optional[float] = None
    eligible_amount: Optional[float] = None
    proof_available: Optional[bool] = None
    notes: Optional[str] = None


class TaxAuditFinding(BaseModel):
    severity: str             # critical | high | medium | low | info
    category: str             # mismatch | missing_document | under_reported |
                              # over_claimed | compliance | opportunity
    finding: str
    recommendation: str
    potential_impact: Optional[float] = None


class IncomeBreakdown(BaseModel):
    gross_salary: Optional[float] = None
    business_income: Optional[float] = None
    freelance_income: Optional[float] = None
    rental_income: Optional[float] = None
    interest_income: Optional[float] = None
    dividend_income: Optional[float] = None
    other_income: Optional[float] = None
    total_gross_income: float = 0.0
    sources: List[IncomeSource] = []


class CapitalGainsBreakdown(BaseModel):
    equity_stcg: Optional[float] = None
    equity_ltcg: Optional[float] = None
    mf_stcg: Optional[float] = None
    mf_ltcg: Optional[float] = None
    property_gains: Optional[float] = None
    gold_gains: Optional[float] = None
    other_gains: Optional[float] = None
    total_short_term: float = 0.0
    total_long_term: float = 0.0
    transactions: List[CapitalGain] = []


class CryptoBreakdown(BaseModel):
    total_buy_value: Optional[float] = None
    total_sell_value: Optional[float] = None
    total_gains: Optional[float] = None
    total_losses: Optional[float] = None
    net_gain_loss: Optional[float] = None
    mining_income: Optional[float] = None
    staking_income: Optional[float] = None
    airdrop_income: Optional[float] = None
    nft_gains: Optional[float] = None
    total_tds_deducted: Optional[float] = None
    tax_liability: Optional[float] = None
    transactions: List[CryptoTransaction] = []
    exchanges_used: List[str] = []
    accounting_method: Optional[str] = None  # FIFO | LIFO | HIFO | Average


class DeductionsBreakdown(BaseModel):
    section_80c: Optional[float] = None
    section_80d: Optional[float] = None
    section_80e: Optional[float] = None
    section_80g: Optional[float] = None
    section_80tta: Optional[float] = None
    hra_exemption: Optional[float] = None
    lta_exemption: Optional[float] = None
    standard_deduction: Optional[float] = None
    home_loan_interest: Optional[float] = None
    nps_additional: Optional[float] = None
    other_deductions: Optional[float] = None
    total_deductions: float = 0.0
    items: List[Deduction] = []


class TaxSlabBreakdown(BaseModel):
    slab: str
    rate: float
    income_in_slab: float
    tax: float


class TaxCalculation(BaseModel):
    gross_income: float = 0.0
    total_deductions: float = 0.0
    taxable_income: float = 0.0
    basic_tax: float = 0.0
    surcharge: float = 0.0
    cess: float = 0.0
    total_tax_liability: float = 0.0
    tds_already_paid: float = 0.0
    advance_tax_paid: float = 0.0
    self_assessment_tax_due: float = 0.0
    refund_due: float = 0.0
    effective_tax_rate: float = 0.0
    slab_breakdown: List[TaxSlabBreakdown] = []
    regime_used: Optional[str] = None          # old | new (India)
    regime_comparison: Optional[Dict] = None   # India: old vs new comparison
    crypto_tax: Optional[float] = None
    capital_gains_tax: Optional[float] = None


class AuditReport(BaseModel):
    compliance_score: int = 0       # 0–100
    findings: List[TaxAuditFinding] = []
    critical_issues: int = 0
    high_issues: int = 0
    medium_issues: int = 0
    summary: Optional[str] = None


class OptimizationSuggestion(BaseModel):
    priority: str                   # high | medium | low
    category: str                   # deduction | exemption | regime | timing | investment
    title: str
    description: str
    estimated_savings: Optional[float] = None
    action_required: str
    deadline: Optional[str] = None


class OptimizationReport(BaseModel):
    total_potential_savings: float = 0.0
    suggestions: List[OptimizationSuggestion] = []


class FilingInfo(BaseModel):
    recommended_form: Optional[str] = None  # ITR-1/2/3/4 | 1040 | SA100 etc.
    filing_deadline: Optional[str] = None
    filing_mode: Optional[str] = None       # online | offline
    jurisdiction: Optional[str] = None
    special_notes: List[str] = []


# ── Main Response Models ───────────────────────────────────────────────────────

class TaxAnalysisResult(BaseModel):
    analysis_id: str
    country: str
    country_code: str
    tax_year: str
    entity_type: str                         # individual | business
    currency: str
    analysis_timestamp: str
    documents_processed: List[DocumentInfo] = []
    income: IncomeBreakdown = IncomeBreakdown()
    capital_gains: CapitalGainsBreakdown = CapitalGainsBreakdown()
    crypto: CryptoBreakdown = CryptoBreakdown()
    deductions: DeductionsBreakdown = DeductionsBreakdown()
    tax_calculation: TaxCalculation = TaxCalculation()
    audit: AuditReport = AuditReport()
    optimization: OptimizationReport = OptimizationReport()
    filing: FilingInfo = FilingInfo()
    raw_summary: Optional[str] = None
    processing_time_ms: int = 0
    warnings: List[str] = []


class TaxAnalysisResponse(BaseModel):
    success: bool
    analysis_id: str
    data: Optional[TaxAnalysisResult] = None
    error: Optional[str] = None
    processing_time_ms: int = 0


class SupportedCountry(BaseModel):
    name: str
    code: str
    currency: str
    tax_year_format: str
    crypto_tax_regime: str
    notes: str


class HealthResponse(BaseModel):
    status: str
    model: str
    version: str
    supported_countries: int
