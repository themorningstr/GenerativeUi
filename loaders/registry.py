"""This is loader registry for GenerativeUi."""


from pathlib import Path
from typing import Any, Dict

from loaders import CSVLoader, XLSXLoader, JSONLoader, DOCXLoader, PDFLoader
from logs import get_logger

logger = get_logger(__name__)

LOADER_REGISTRY: Dict[str, object] = {
    ".csv": CSVLoader(),
    ".xlsx": XLSXLoader(),
    ".xls": XLSXLoader(),
    ".json": JSONLoader(),
    ".docx": DOCXLoader(),
    ".pdf": PDFLoader(),
}


def get_loader(file_path: Path):
    """
    Retrieve the appropriate loader based on file extension.
    """
    suffix = file_path.suffix.lower()

    loader = LOADER_REGISTRY.get(suffix)
    if not loader:
        raise ValueError(f"No loader found for extension: {suffix}")
        logger.error(f"No loader found for extension: {suffix}")

    return loader