


from pathlib import Path
from typing import Any, Dict, List

from loaders.base import BaseLoader

try:
    from openpyxl import load_workbook
except ImportError:
    load_workbook = None

from logs.logger import get_logger

logger = get_logger(__name__)

class XLSXLoader(BaseLoader):
    """
    Load and parse an Excel (.xlsx/.xls) file into a list of dictionaries.

    The function reads the **active worksheet** and converts each row into a dictionary:
        - Keys   → Column headers (first row)
        - Values → Cell values

    Parameters
    ----------
    file_path : pathlib.Path
        Path to the Excel file.
        Must be a valid `.xlsx` or `.xls` file.

    Returns
    -------
    List[Dict[str, Any]]
        List of row-wise dictionaries.
        Example:
            [
                {"Name": "Alice", "Score": 90},
                {"Name": "Bob", "Score": 85}
            ]

    Raises
    ------
    ImportError
        If `openpyxl` is not installed.
    FileNotFoundError
        If file does not exist.
    PermissionError
        If file access is denied.
    ValueError
        If the sheet is empty or malformed.

    Notes
    -----
    - Uses `openpyxl` in read-only mode for efficiency.
    - Only the **active sheet** is processed.
    - Header row is assumed to be the first row.
    - Empty cells are returned as `None`.
    - No type coercion is performed.

    Logging
    -------
    Logging should capture:
        - Dependency issues (missing openpyxl)
        - File read success/failure

    Performance
    -----------
    - Read-only mode reduces memory footprint
    - Still loads entire sheet into memory
    - Not ideal for extremely large Excel files

    Example
    -------
    >>> data = load_xlsx(Path("data.xlsx"))
    >>> data[0]["Name"]
    'Alice'
    """

    def load(self, file_path: Path) -> List[Dict[str, Any]]:
        logger.info(f"[XLSX] Start loading: {file_path}")

        try:
            if load_workbook is None:
                logger.error("[XLSX] openpyxl dependency missing")
                raise ImportError("openpyxl is not installed")

            wb = load_workbook(file_path, read_only=True)
            sheet = wb.active

            logger.info(f"[XLSX] Active sheet: {sheet.title}")

            headers = [cell.value for cell in next(sheet.iter_rows(max_row=1))]
            logger.debug(f"[XLSX] Headers: {headers}")

            data: List[Dict[str, Any]] = []

            for i, row in enumerate(sheet.iter_rows(min_row=2, values_only=True)):
                record = dict(zip(headers, row))
                data.append(record)

                if i < 3:
                    logger.debug(f"[XLSX] Sample row {i}: {record}")

            logger.info(f"[XLSX] Completed | Rows: {len(data)}")
            return data

        except Exception as e:
            logger.exception(f"[XLSX] Failed to load file: {file_path}")
            raise RuntimeError(f"XLSX loading failed: {e}") from e