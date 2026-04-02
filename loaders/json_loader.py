"""Loader for JSON files."""


import json
from pathlib import Path
from typing import Any, Dict, List, Union

from loaders.base import BaseLoader
from logs.logger import get_logger

logger = get_logger(__name__)

class JSONLoader(BaseLoader):
    """
    Load and parse a JSON file into native Python data structures.

    The function reads the JSON file and deserializes it into:
        - dict  → for JSON objects
        - list  → for JSON arrays

    Parameters
    ----------
    file_path : pathlib.Path
        Path to the JSON file.
        Must contain valid JSON.

    Returns
    -------
    Union[Dict[str, Any], List[Any]]
        Parsed JSON content.

    Raises
    ------
    FileNotFoundError
        If file does not exist.
    PermissionError
        If file cannot be accessed.
    json.JSONDecodeError
        If JSON is invalid or malformed.

    Notes
    -----
    - Uses Python's built-in `json` module.
    - Preserves original structure and types.
    - No schema validation is applied.

    Logging
    -------
    Caller should log:
        - File read attempts
        - Decode failures

    Performance
    -----------
    - Entire file is loaded into memory
    - Suitable for small to medium JSON files

    Example
    -------
    >>> data = load_json(Path("config.json"))
    >>> isinstance(data, dict)
    True
    """

    def load(self, file_path: Path) -> Union[Dict[str, Any], List[Any]]:
        logger.info(f"[JSON] Start loading: {file_path}")

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            logger.info(f"[JSON] Loaded successfully | Type: {type(data).__name__}")

            if isinstance(data, list):
                logger.info(f"[JSON] Records: {len(data)}")
            elif isinstance(data, dict):
                logger.debug(f"[JSON] Keys: {list(data.keys())[:5]}")

            return data

        except json.JSONDecodeError as e:
            logger.error(f"[JSON] Invalid JSON format: {e}")
            raise

        except Exception as e:
            logger.exception(f"[JSON] Failed to load file: {file_path}")
            raise RuntimeError(f"JSON loading failed: {e}") from e