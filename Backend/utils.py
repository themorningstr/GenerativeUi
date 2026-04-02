""" This File contains utility functions for GenerativeUi. """


from pathlib import Path
from typing import Any, Union

from pydantic import ValidationError

from loaders import get_loader
from logs import get_logger
from schema import FilePathModel

logger = get_logger(__name__)


def load_file_content(path: Union[str, Path]) -> Any:
    """
    Entry point for loading file content using extension-based dispatch.
    """

    try:
        validated = FilePathModel(path=str(path))
        file_path = Path(validated.path)

        logger.info(f"Loading file: {file_path}")

        loader = get_loader(file_path)
        result = loader.load(file_path)

        logger.info("File loaded successfully")
        return result

    except ValidationError as ve:
        logger.error(f"Validation error: {ve}")
        raise

    except Exception as e:
        logger.exception("Failed to load file")
        raise RuntimeError(f"Error: {e}") from e