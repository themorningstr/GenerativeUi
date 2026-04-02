"""Loader for CSV files."""


import csv
from pathlib import Path
from typing import Any, Dict, List

from loaders.base import BaseLoader
from logs.logger import get_logger

logger = get_logger(__name__)

class CSVLoader(BaseLoader):
    """
    Load and parse a CSV (Comma-Separated Values) file into a list of dictionaries.

    Each row in the CSV file is converted into a dictionary where:
        - Keys   → Column headers (from the first row)
        - Values → Row values (as strings by default)

    Parameters
    ----------
    file_path : pathlib.Path
        Absolute or relative path to the CSV file.
        Must point to an existing, readable file.

    Returns
    -------
    List[Dict[str, Any]]
        A list of dictionaries representing rows in the CSV file.
        Example:
            [
                {"name": "John", "age": "25"},
                {"name": "Jane", "age": "30"}
            ]

    Raises
    ------
    FileNotFoundError
        If the file does not exist.
    PermissionError
        If the file cannot be accessed due to permission issues.
    UnicodeDecodeError
        If the file encoding is incompatible with UTF-8.
    csv.Error
        If CSV parsing fails due to malformed structure.

    Notes
    -----
    - Uses Python's built-in `csv.DictReader`.
    - All values are returned as strings unless explicitly cast downstream.
    - Assumes the first row contains headers.
    - Does not perform schema validation or type inference.

    Logging
    -------
    Expected to be logged at the caller level:
        - File access start
        - Success or failure

    Performance
    -----------
    - Memory complexity: O(n) where n = number of rows
    - Suitable for small to moderately large files
    - Not optimized for very large streaming datasets

    Example
    -------
    >>> data = load_csv(Path("data.csv"))
    >>> data[0]["name"]
    'John'
    """

    def load(self, file_path: Path) -> List[Dict[str, Any]]:
        logger.info(f"[CSV] Start loading: {file_path}")

        try:
            with open(file_path, mode="r", encoding="utf-8") as f:
                reader = csv.DictReader(f)

                data: List[Dict[str, Any]] = []
                for i, row in enumerate(reader):
                    data.append(row)
                    if i < 3:
                        logger.debug(f"[CSV] Sample row {i}: {row}")

            logger.info(f"[CSV] Completed | Rows: {len(data)}")
            return data

        except FileNotFoundError:
            logger.error(f"[CSV] File not found: {file_path}")
            raise

        except Exception as e:
            logger.exception(f"[CSV] Failed to load file: {file_path}")
            raise RuntimeError(f"CSV loading failed: {e}") from e