"""Loader from DOCX files."""


from pathlib import Path

from loaders.base import BaseLoader

try:
    import docx
except ImportError:
    docx = None

from logs.logger import get_logger

logger = get_logger(__name__)

class DOCXLoader(BaseLoader):
    """
    Extract and concatenate text content from a Microsoft Word (.docx) file.

    The function reads all paragraphs in the document and joins them into
    a single string separated by newline characters.

    Parameters
    ----------
    file_path : pathlib.Path
        Path to the `.docx` file.

    Returns
    -------
    str
        Full textual content of the document.

    Raises
    ------
    ImportError
        If `python-docx` is not installed.
    FileNotFoundError
        If file does not exist.
    PermissionError
        If file access is denied.
    Exception
        For general parsing failures.

    Notes
    -----
    - Uses `python-docx` library.
    - Only extracts paragraph text (ignores images, tables, headers, footers).
    - Formatting (bold, italic, etc.) is not preserved.
    - Order of text follows document structure.

    Logging
    -------
    Should log:
        - Missing dependency
        - File read status

    Limitations
    -----------
    - Does not extract:
        - Tables
        - Embedded media
        - Metadata

    Performance
    -----------
    - Efficient for standard documents
    - May slow down for very large files

    Example
    -------
    >>> text = load_docx(Path("report.docx"))
    >>> print(text[:100])
    """

    def load(self, file_path: Path) -> str:
        logger.info(f"[DOCX] Start loading: {file_path}")

        try:
            if docx is None:
                logger.error("[DOCX] python-docx dependency missing")
                raise ImportError("python-docx is not installed")

            document = docx.Document(file_path)
            paragraphs = [p.text for p in document.paragraphs]

            logger.info(f"[DOCX] Paragraphs: {len(paragraphs)}")

            if paragraphs:
                logger.debug(f"[DOCX] First paragraph: {paragraphs[0][:100]}")

            return "\n".join(paragraphs)

        except Exception as e:
            logger.exception(f"[DOCX] Failed to load file: {file_path}")
            raise RuntimeError(f"DOCX loading failed: {e}") from e