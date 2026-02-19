import io
import json
import os
import re
from typing import List

from prompts import DOCUMENT_EXTRACTION_PROMPT, TAX_ANALYSIS_PROMPT, CRYPTO_CSV_EXTRACTION_PROMPT
from tax_rules import get_country_rules
from utils import (
    pdf_to_images, image_to_base64, normalize_image,
    get_file_extension, read_csv_as_text, read_excel_as_text,
    is_text_file, is_image_file
)


class TaxationAgent:
    def __init__(self):
        self.provider = os.getenv("AI_PROVIDER", "anthropic").lower()
        if self.provider == "anthropic":
            self._init_claude()
        elif self.provider == "gemini":
            self._init_gemini()
        else:
            raise ValueError(f"Unknown AI_PROVIDER '{self.provider}'. Use 'anthropic' or 'gemini'.")

    # ── Provider Init ──────────────────────────────────────────────────────────

    def _init_claude(self):
        import anthropic
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise EnvironmentError("ANTHROPIC_API_KEY is not set.")
        self.claude = anthropic.Anthropic(api_key=api_key)
        self.model = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")
        print(f"  Provider : Anthropic Claude | Model: {self.model}")

    def _init_gemini(self):
        import google.generativeai as genai
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise EnvironmentError("GEMINI_API_KEY is not set.")
        genai.configure(api_key=api_key)
        self.model = os.getenv("GEMINI_MODEL", "gemini-1.5-pro")
        self.gemini = genai.GenerativeModel(self.model)
        print(f"  Provider : Google Gemini | Model: {self.model}")

    # ── AI Calls ───────────────────────────────────────────────────────────────

    def _call_vision(self, image_bytes: bytes, media_type: str, prompt: str) -> str:
        if self.provider == "anthropic":
            msg = self.claude.messages.create(
                model=self.model,
                max_tokens=8096,
                messages=[{
                    "role": "user",
                    "content": [
                        {"type": "image", "source": image_to_base64(image_bytes, media_type)},
                        {"type": "text", "text": prompt},
                    ],
                }],
            )
            return msg.content[0].text.strip()
        else:
            from PIL import Image
            img = Image.open(io.BytesIO(image_bytes))
            response = self.gemini.generate_content([prompt, img])
            return response.text.strip()

    def _call_text(self, prompt: str) -> str:
        if self.provider == "anthropic":
            msg = self.claude.messages.create(
                model=self.model,
                max_tokens=8096,
                messages=[{"role": "user", "content": prompt}],
            )
            return msg.content[0].text.strip()
        else:
            response = self.gemini.generate_content(prompt)
            return response.text.strip()

    # ── JSON Parsing ───────────────────────────────────────────────────────────

    def _parse_json(self, raw: str) -> dict:
        cleaned = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.MULTILINE)
        cleaned = re.sub(r"\s*```$", "", cleaned, flags=re.MULTILINE).strip()
        return json.loads(cleaned)

    # ── Document Extraction ────────────────────────────────────────────────────

    def _extract_from_image_bytes(self, image_bytes: bytes, media_type: str = "image/png") -> dict:
        raw = self._call_vision(image_bytes, media_type, DOCUMENT_EXTRACTION_PROMPT)
        try:
            return self._parse_json(raw)
        except Exception:
            return {"raw_text": raw, "parse_error": True}

    def _extract_from_text(self, text_content: str, filename: str) -> dict:
        ext = get_file_extension(filename)
        if ext in ("csv", "txt") and any(
            kw in text_content[:500].lower()
            for kw in ["btc", "eth", "crypto", "bitcoin", "usdt", "binance", "wazirx", "coindcx", "coinbase"]
        ):
            prompt = CRYPTO_CSV_EXTRACTION_PROMPT + f"\n\nDATA:\n{text_content[:15000]}"
        else:
            prompt = DOCUMENT_EXTRACTION_PROMPT + f"\n\nDOCUMENT CONTENT (text format):\n{text_content[:15000]}"
        raw = self._call_text(prompt)
        try:
            return self._parse_json(raw)
        except Exception:
            return {"raw_text": raw, "parse_error": True}

    def extract_document(self, file_bytes: bytes, filename: str) -> dict:
        """Extract financial data from a single document."""
        ext = get_file_extension(filename)

        if ext == "pdf":
            page_images = pdf_to_images(file_bytes)
            if not page_images:
                return {"error": "Empty PDF"}
            # For multi-page PDFs, process up to 5 pages and merge
            results = []
            for i, page_img in enumerate(page_images[:5]):
                result = self._extract_from_image_bytes(page_img)
                results.append(result)
            return self._merge_document_extractions(results)

        elif is_image_file(filename):
            norm_bytes, media_type = normalize_image(file_bytes, filename)
            return self._extract_from_image_bytes(norm_bytes, media_type)

        elif ext == "xlsx" or ext == "xls":
            text = read_excel_as_text(file_bytes)
            return self._extract_from_text(text, filename)

        elif ext in ("csv", "txt"):
            text = read_csv_as_text(file_bytes)
            return self._extract_from_text(text, filename)

        else:
            return {"error": f"Unsupported file type: {ext}"}

    def _merge_document_extractions(self, results: List[dict]) -> dict:
        """Merge multi-page extraction results."""
        if len(results) == 1:
            return results[0]
        combined = json.dumps(results, indent=2)
        prompt = f"""Merge these JSON extractions from multiple pages of the same document into one coherent JSON.
Combine all lists (income_items, crypto_transactions, capital_gains_transactions, investment_proofs).
For scalar fields, use the most complete/accurate value found.
Return ONLY valid JSON.

Pages:
{combined[:12000]}"""
        raw = self._call_text(prompt)
        try:
            return self._parse_json(raw)
        except Exception:
            return results[0]

    # ── Main Tax Analysis ──────────────────────────────────────────────────────

    def analyze(
        self,
        documents: List[dict],          # list of {"filename": ..., "data": extracted_dict}
        country: str,
        tax_year: str,
        entity_type: str = "individual",
        additional_info: dict = None,
    ) -> dict:
        """
        Run complete tax analysis on extracted document data.
        Returns the full tax analysis as a dict.
        """
        country_info = get_country_rules(country)
        additional_info = additional_info or {}

        # Build combined extracted data string
        extracted_data_parts = []
        for i, doc in enumerate(documents, 1):
            extracted_data_parts.append(
                f"--- Document {i}: {doc['filename']} ---\n{json.dumps(doc['data'], indent=2)}"
            )
        extracted_data_str = "\n\n".join(extracted_data_parts)

        # Build the analysis prompt
        prompt = TAX_ANALYSIS_PROMPT.format(
            country=country_info["name"],
            country_code=country_info["code"],
            tax_year=tax_year,
            entity_type=entity_type,
            additional_info=json.dumps(additional_info),
            tax_rules=country_info["rules"],
            extracted_data=extracted_data_str[:20000],  # stay within context
        )

        raw = self._call_text(prompt)

        try:
            return self._parse_json(raw)
        except json.JSONDecodeError:
            # If full JSON fails, return structured error with raw text
            return {
                "country": country_info["name"],
                "country_code": country_info["code"],
                "tax_year": tax_year,
                "entity_type": entity_type,
                "currency": country_info["currency"],
                "raw_summary": raw[:3000],
                "parse_error": True,
                "warnings": ["Full structured analysis could not be parsed. Raw summary provided."],
            }
