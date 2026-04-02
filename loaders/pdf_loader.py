"""Loader for PDF files"""


from pathlib import Path
from typing import List

from loaders.base import BaseLoader

try:
    from PyPDF2 import PdfReader
except ImportError:
    PdfReader = None

from logs.logger import get_logger

logger = get_logger(__name__)


class PDFLoader(BaseLoader):
    """
    Extract text content from a PDF file by iterating through its pages.

    Each page's text is extracted and concatenated into a single string.

    Parameters
    ----------
    file_path : pathlib.Path
        Path to the PDF file.

    Returns
    -------
    str
        Combined text content of all pages.

    Raises
    ------
    ImportError
        If `PyPDF2` is not installed.
    FileNotFoundError
        If file does not exist.
    PermissionError
        If file access is denied.
    Exception
        For unexpected parsing issues.

    Notes
    -----
    - Uses `PyPDF2.PdfReader`.
    - Extraction quality depends on PDF structure.
    - Scanned PDFs (images) will not yield meaningful text.

    Logging
    -------
    - Logs warnings for individual page extraction failures
    - Logs overall success/failure at caller level

    Limitations
    -----------
    - No OCR support (use Tesseract for scanned PDFs)
    - Formatting and layout are not preserved
    - May produce inconsistent results for complex PDFs

    Performance
    -----------
    - Iterates page by page
    - Memory efficient for most use cases

    Example
    -------
    text = load_pdf(Path("document.pdf"))
    len(text) > 0
    True
    """

    def load(self, file_path: Path) -> str:
        logger.info(f"[PDF] Start loading: {file_path}")

        try:
            if PdfReader is None:
                logger.error("[PDF] PyPDF2 dependency missing")
                raise ImportError("PyPDF2 is not installed")

            reader = PdfReader(file_path)
            total_pages = len(reader.pages)

            logger.info(f"[PDF] Total pages: {total_pages}")

            text_parts: List[str] = []

            for i, page in enumerate(reader.pages):
                try:
                    text = page.extract_text() or ""
                    text_parts.append(text)

                    logger.debug(f"[PDF] Page {i} extracted | Length: {len(text)}")

                except Exception as e:
                    logger.warning(f"[PDF] Page {i} extraction failed: {e}")

            logger.info(f"[PDF] Completed extraction")

            return "\n".join(text_parts)

        except Exception as e:
            logger.exception(f"[PDF] Failed to load file: {file_path}")
            raise RuntimeError(f"PDF loading failed: {e}") from e