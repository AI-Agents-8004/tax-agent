import base64
import io
import os
from typing import List

import fitz  # PyMuPDF
from PIL import Image

ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg", "webp", "tiff", "csv", "xlsx", "xls", "txt"}
MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", "20"))


def validate_file(filename: str, file_size_bytes: int) -> None:
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError(f"File type '.{ext}' not supported. Allowed: {', '.join(ALLOWED_EXTENSIONS)}")
    max_bytes = MAX_FILE_SIZE_MB * 1024 * 1024
    if file_size_bytes > max_bytes:
        raise ValueError(f"File too large ({file_size_bytes / 1024 / 1024:.1f} MB). Max: {MAX_FILE_SIZE_MB} MB")


def get_file_extension(filename: str) -> str:
    return filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


def pdf_to_images(pdf_bytes: bytes, dpi: int = 150) -> List[bytes]:
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    images = []
    for page in doc:
        mat = fitz.Matrix(dpi / 72, dpi / 72)
        pix = page.get_pixmap(matrix=mat)
        images.append(pix.tobytes("png"))
    doc.close()
    return images


def image_to_base64(image_bytes: bytes, media_type: str = "image/png") -> dict:
    encoded = base64.standard_b64encode(image_bytes).decode("utf-8")
    return {"type": "base64", "media_type": media_type, "data": encoded}


def normalize_image(image_bytes: bytes, filename: str) -> tuple[bytes, str]:
    img = Image.open(io.BytesIO(image_bytes))
    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGB")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue(), "image/png"


def read_csv_as_text(file_bytes: bytes) -> str:
    """Read CSV/text file as UTF-8 string for text-based AI processing."""
    try:
        return file_bytes.decode("utf-8")
    except UnicodeDecodeError:
        return file_bytes.decode("latin-1")


def read_excel_as_text(file_bytes: bytes) -> str:
    """Convert Excel to CSV-like text for AI processing."""
    import openpyxl
    wb = openpyxl.load_workbook(io.BytesIO(file_bytes), data_only=True)
    lines = []
    for sheet in wb.worksheets:
        lines.append(f"=== Sheet: {sheet.title} ===")
        for row in sheet.iter_rows(values_only=True):
            row_str = ",".join(str(c) if c is not None else "" for c in row)
            if row_str.replace(",", "").strip():
                lines.append(row_str)
    return "\n".join(lines)


def is_text_file(filename: str) -> bool:
    return get_file_extension(filename) in {"csv", "txt", "xls", "xlsx"}


def is_image_file(filename: str) -> bool:
    return get_file_extension(filename) in {"png", "jpg", "jpeg", "webp", "tiff"}
