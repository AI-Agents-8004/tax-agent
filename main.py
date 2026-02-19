import base64
import io
import os
import time
import uuid
from contextlib import asynccontextmanager
from datetime import datetime
from typing import List, Literal, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, Query, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from fastmcp import FastMCP

load_dotenv()

from agent import TaxationAgent
from exports import to_excel, to_csv
from models import (
    TaxAnalysisResponse, TaxAnalysisResult, HealthResponse,
    SupportedCountry, DocumentInfo,
    IncomeBreakdown, CapitalGainsBreakdown, CryptoBreakdown,
    DeductionsBreakdown, TaxCalculation, AuditReport, OptimizationReport, FilingInfo,
)
from tax_rules import get_country_rules, SUPPORTED_COUNTRIES
from utils import validate_file

# ── MCP ────────────────────────────────────────────────────────────────────────

mcp = FastMCP(
    name="Taxation Agent",
    instructions=(
        "AI tax analyst supporting India (primary), USA, UK, Australia, Singapore, UAE, Canada, Germany. "
        "Handles income tax, crypto tax, capital gains, deductions, audits, and optimization. "
        "Provide a base64-encoded tax document and country name to get a full tax analysis."
    ),
)


@mcp.tool()
def analyze_tax_document(file_base64: str, filename: str, country: str, tax_year: str = "2024-25") -> dict:
    """
    Analyze a tax document and return complete tax analysis.
    Args:
        file_base64: Base64-encoded document (PDF, PNG, JPG, CSV, XLSX).
        filename: Original filename with extension.
        country: Country name (e.g., 'india', 'usa', 'uk').
        tax_year: Tax year (e.g., '2024-25' for India, '2024' for USA).
    Returns:
        Full structured tax analysis.
    """
    file_bytes = base64.b64decode(file_base64)
    a = _get_agent()
    extracted = a.extract_document(file_bytes, filename)
    result = a.analyze(
        documents=[{"filename": filename, "data": extracted}],
        country=country,
        tax_year=tax_year,
    )
    return result


@mcp.tool()
def list_supported_countries() -> dict:
    """Returns all countries supported by this taxation agent."""
    return {k: {
        "name": v["name"], "code": v["code"], "currency": v["currency"],
        "crypto_tax_regime": v["crypto_tax_regime"],
    } for k, v in SUPPORTED_COUNTRIES.items()}


# ── Lifespan ───────────────────────────────────────────────────────────────────

_agent: TaxationAgent | None = None


def _get_agent() -> TaxationAgent:
    global _agent
    if _agent is None:
        _agent = TaxationAgent()
    return _agent


@asynccontextmanager
async def lifespan(app: FastAPI):
    global _agent
    _agent = TaxationAgent()
    print(f"✅ Taxation Agent ready | provider: {_agent.provider} | model: {_agent.model}")
    yield
    print("🛑 Shutting down Taxation Agent.")


# ── App ────────────────────────────────────────────────────────────────────────

app = FastAPI(
    title="Taxation Agent",
    description=(
        "AI-powered tax analysis agent. Upload tax documents (salary slips, Form 16, "
        "trading reports, crypto CSVs, bank statements, investment proofs) and get "
        "complete tax calculation, audit, and optimization — for India, USA, UK, and more.\n\n"
        "Supports **REST**, **A2A** (Google Agent-to-Agent), and **MCP** protocols."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/sse", mcp.sse_app())


# ── Info ───────────────────────────────────────────────────────────────────────

@app.get("/", tags=["Info"])
def root(request: Request):
    base = str(request.base_url).rstrip("/")
    return {
        "name": "Taxation Agent",
        "version": "1.0.0",
        "provider": _agent.provider if _agent else "loading",
        "model": _agent.model if _agent else "loading",
        "endpoints": {
            "docs":       f"{base}/docs",
            "health":     f"{base}/health",
            "countries":  f"{base}/countries",
            "analyze":    f"POST {base}/analyze",
            "a2a_card":   f"{base}/.well-known/agent.json",
            "a2a_tasks":  f"POST {base}/a2a",
            "mcp":        f"{base}/sse",
        },
    }


@app.get("/health", response_model=HealthResponse, tags=["Info"])
def health():
    return HealthResponse(
        status="ok",
        model=_agent.model if _agent else "loading",
        version="1.0.0",
        supported_countries=len(SUPPORTED_COUNTRIES),
    )


@app.get("/countries", tags=["Info"])
def list_countries():
    """List all supported countries with their tax regime details."""
    return [
        SupportedCountry(
            name=v["name"], code=v["code"], currency=v["currency"],
            tax_year_format=v["tax_year_format"],
            crypto_tax_regime=v["crypto_tax_regime"],
            notes=v["notes"],
        )
        for v in SUPPORTED_COUNTRIES.values()
    ]


# ── Core: Analyze ──────────────────────────────────────────────────────────────

@app.post("/analyze", tags=["Tax Analysis"])
async def analyze(
    files: List[UploadFile] = File(...),
    country: str = Form(..., description="Country name e.g. india, usa, uk, australia, singapore, uae, canada, germany"),
    tax_year: str = Form(..., description="Tax year e.g. 2024-25 (India), 2024 (USA/UK)"),
    entity_type: str = Form(default="individual", description="individual or business"),
    regime: Optional[str] = Form(default=None, description="India only: old or new (leave blank for auto-comparison)"),
    age: Optional[int] = Form(default=None, description="Age of taxpayer (affects senior citizen rules)"),
    residential_status: Optional[str] = Form(default="resident", description="resident | non_resident | not_ordinarily_resident"),
    format: Literal["json", "excel", "csv"] = Query(default="json", description="Output format"),
):
    """
    Upload one or more tax documents and get a complete tax analysis.

    **Supported document types (auto-detected):**
    - Salary slips / payslips
    - Form 16 (India TDS certificate)
    - Bank statements (PDF or CSV)
    - Stock trading P&L reports (Zerodha, Groww, Upstox, Angel One, etc.)
    - Crypto transaction history (Binance, WazirX, CoinDCX, Coinbase, CSV exports)
    - Investment proofs (80C — ELSS, PPF, LIC, etc.)
    - Mutual fund statements
    - Property sale / purchase documents
    - Business income statements
    - GST returns
    - ITR acknowledgements / forms

    **Output formats:** json | excel | csv
    """
    analysis_id = str(uuid.uuid4())
    start = time.time()

    max_files = int(os.getenv("MAX_FILES_PER_REQUEST", "10"))
    if len(files) > max_files:
        raise HTTPException(status_code=422, detail=f"Max {max_files} files per request.")

    # Validate all files
    for f in files:
        try:
            content = await f.read()
            await f.seek(0)
            validate_file(f.filename, len(content))
        except ValueError as e:
            raise HTTPException(status_code=422, detail=f"{f.filename}: {e}")

    # Extract data from each document
    extracted_docs = []
    doc_infos = []
    for f in files:
        content = await f.read()
        try:
            data = _agent.extract_document(content, f.filename)
        except Exception as e:
            data = {"error": str(e), "filename": f.filename}

        extracted_docs.append({"filename": f.filename, "data": data})
        doc_infos.append(DocumentInfo(
            filename=f.filename,
            document_type=data.get("document_type_detected", "auto"),
            pages=data.get("pages", 1),
        ))

    # Build additional info for context
    additional_info = {
        "regime": regime,
        "age": age,
        "residential_status": residential_status,
    }

    # Run full tax analysis
    try:
        raw_result = _agent.analyze(
            documents=extracted_docs,
            country=country,
            tax_year=tax_year,
            entity_type=entity_type,
            additional_info=additional_info,
        )
    except Exception as e:
        elapsed = int((time.time() - start) * 1000)
        return TaxAnalysisResponse(
            success=False,
            analysis_id=analysis_id,
            error=str(e),
            processing_time_ms=elapsed,
        )

    elapsed = int((time.time() - start) * 1000)

    # Build TaxAnalysisResult from raw dict
    result = _build_result(raw_result, analysis_id, doc_infos, elapsed)

    if format == "json":
        return TaxAnalysisResponse(success=True, analysis_id=analysis_id, data=result, processing_time_ms=elapsed)

    base_name = f"tax_analysis_{country}_{tax_year}".replace("/", "-").replace(" ", "_")

    if format == "excel":
        return StreamingResponse(
            content=io.BytesIO(to_excel(result)),
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={"Content-Disposition": f'attachment; filename="{base_name}.xlsx"'},
        )

    if format == "csv":
        return StreamingResponse(
            content=io.BytesIO(to_csv(result)),
            media_type="text/csv",
            headers={"Content-Disposition": f'attachment; filename="{base_name}.csv"'},
        )


def _build_result(raw: dict, analysis_id: str, doc_infos: list, elapsed: int) -> TaxAnalysisResult:
    """Map raw AI dict output to TaxAnalysisResult model."""
    def safe(d, key, default=None):
        return d.get(key, default) if isinstance(d, dict) else default

    country_info = get_country_rules(raw.get("country", ""))

    return TaxAnalysisResult(
        analysis_id=analysis_id,
        country=raw.get("country", ""),
        country_code=raw.get("country_code", country_info.get("code", "XX")),
        tax_year=raw.get("tax_year", ""),
        entity_type=raw.get("entity_type", "individual"),
        currency=raw.get("currency", country_info.get("currency", "USD")),
        analysis_timestamp=datetime.utcnow().isoformat() + "Z",
        documents_processed=doc_infos,
        income=IncomeBreakdown(**{k: v for k, v in (raw.get("income") or {}).items()
                                  if k in IncomeBreakdown.model_fields}) if raw.get("income") else IncomeBreakdown(),
        capital_gains=CapitalGainsBreakdown(**{k: v for k, v in (raw.get("capital_gains") or {}).items()
                                               if k in CapitalGainsBreakdown.model_fields}) if raw.get("capital_gains") else CapitalGainsBreakdown(),
        crypto=CryptoBreakdown(**{k: v for k, v in (raw.get("crypto") or {}).items()
                                  if k in CryptoBreakdown.model_fields}) if raw.get("crypto") else CryptoBreakdown(),
        deductions=DeductionsBreakdown(**{k: v for k, v in (raw.get("deductions") or {}).items()
                                          if k in DeductionsBreakdown.model_fields}) if raw.get("deductions") else DeductionsBreakdown(),
        tax_calculation=TaxCalculation(**{k: v for k, v in (raw.get("tax_calculation") or {}).items()
                                          if k in TaxCalculation.model_fields}) if raw.get("tax_calculation") else TaxCalculation(),
        audit=AuditReport(**{k: v for k, v in (raw.get("audit") or {}).items()
                             if k in AuditReport.model_fields}) if raw.get("audit") else AuditReport(),
        optimization=OptimizationReport(**{k: v for k, v in (raw.get("optimization") or {}).items()
                                           if k in OptimizationReport.model_fields}) if raw.get("optimization") else OptimizationReport(),
        filing=FilingInfo(**{k: v for k, v in (raw.get("filing") or {}).items()
                             if k in FilingInfo.model_fields}) if raw.get("filing") else FilingInfo(),
        raw_summary=raw.get("raw_summary"),
        processing_time_ms=elapsed,
        warnings=raw.get("warnings", []),
    )


# ── A2A: Agent Card ────────────────────────────────────────────────────────────

@app.get("/.well-known/agent.json", tags=["A2A"])
def agent_card(request: Request):
    base = str(request.base_url).rstrip("/")
    return JSONResponse({
        "name": "Taxation Agent",
        "description": (
            "AI-powered tax analysis agent. Upload salary slips, trading reports, crypto CSVs, "
            "bank statements, Form 16, investment proofs, or any tax document. "
            "Get complete tax calculation, audit findings, and optimization suggestions for "
            "India, USA, UK, Australia, Singapore, UAE, Canada, and Germany."
        ),
        "url": base,
        "version": "1.0.0",
        "provider": {"organization": "AI Agents Marketplace", "url": base},
        "capabilities": {"streaming": False, "pushNotifications": False},
        "authentication": {"schemes": []},
        "defaultInputModes": ["application/json"],
        "defaultOutputModes": ["application/json"],
        "skills": [
            {
                "id": "analyze_tax",
                "name": "Analyze Tax Documents",
                "description": (
                    "Upload base64-encoded tax documents with country and tax year. "
                    "Returns income breakdown, tax liability, deductions, audit findings, and optimization tips."
                ),
                "tags": ["tax", "income-tax", "crypto-tax", "capital-gains", "audit", "india", "usa", "deductions"],
                "examples": [
                    "Calculate my income tax for FY 2024-25",
                    "What is my crypto tax liability in India?",
                    "Analyze my Form 16 and trading reports",
                    "Find all deductions I can claim",
                    "Run a tax audit on my documents",
                    "Compare old vs new tax regime for me",
                ],
            }
        ],
    })


# ── A2A: Task Endpoint ─────────────────────────────────────────────────────────

@app.post("/a2a", tags=["A2A"])
async def a2a_endpoint(request: Request):
    """
    Google A2A Protocol — JSON-RPC 2.0 endpoint.

    Example request:
    ```json
    {
      "jsonrpc": "2.0",
      "method": "tasks/send",
      "id": "1",
      "params": {
        "id": "task-uuid",
        "message": {
          "role": "user",
          "parts": [
            {"type": "file", "file": {"name": "form16.pdf", "mimeType": "application/pdf", "bytes": "<base64>"}},
            {"type": "text", "text": "country=india tax_year=2024-25"}
          ]
        }
      }
    }
    ```
    """
    try:
        body = await request.json()
    except Exception:
        return JSONResponse({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}})

    rpc_id = body.get("id")
    method = body.get("method", "")
    params = body.get("params", {})

    def rpc_error(code, msg):
        return JSONResponse({"jsonrpc": "2.0", "id": rpc_id, "error": {"code": code, "message": msg}})

    if method != "tasks/send":
        return rpc_error(-32601, f"Method '{method}' not supported. Use 'tasks/send'.")

    parts = params.get("message", {}).get("parts", [])
    file_parts = [p.get("file") for p in parts if p.get("type") == "file"]
    text_parts = [p.get("text", "") for p in parts if p.get("type") == "text"]

    if not file_parts:
        return rpc_error(-32602, "No file part found. Send at least one file part with 'name', 'mimeType', and 'bytes'.")

    # Parse text part for country/tax_year
    country = "india"
    tax_year = "2024-25"
    for text in text_parts:
        for segment in text.split():
            if "=" in segment:
                k, _, v = segment.partition("=")
                if k == "country":
                    country = v
                elif k == "tax_year":
                    tax_year = v

    # Process documents
    extracted_docs = []
    doc_infos = []
    for fp in file_parts:
        filename = fp.get("name", "document.pdf")
        try:
            file_bytes = base64.b64decode(fp.get("bytes", ""))
            validate_file(filename, len(file_bytes))
            data = _agent.extract_document(file_bytes, filename)
        except Exception as e:
            data = {"error": str(e)}
        extracted_docs.append({"filename": filename, "data": data})
        doc_infos.append(DocumentInfo(filename=filename, document_type=data.get("document_type_detected", "auto")))

    try:
        raw_result = _agent.analyze(documents=extracted_docs, country=country, tax_year=tax_year)
        result = _build_result(raw_result, str(uuid.uuid4()), doc_infos, 0)
    except Exception as e:
        return rpc_error(-32603, f"Analysis failed: {e}")

    return JSONResponse({
        "jsonrpc": "2.0",
        "id": rpc_id,
        "result": {
            "id": params.get("id", str(uuid.uuid4())),
            "status": {"state": "completed", "timestamp": datetime.utcnow().isoformat() + "Z"},
            "artifacts": [{"name": "tax_analysis", "parts": [{"type": "data", "data": result.model_dump()}]}],
        },
    })


# ── Entry ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", "8000")),
        reload=os.getenv("APP_ENV", "development") == "development",
    )
