"""Base class for file loaders."""


from pathlib import Path
from typing import Any


class BaseLoader:
    """
    Abstract base class for all file loaders.
    """

    def load(self, file_path: Path) -> Any:
        raise NotImplementedError("Loader must implement 'load' method")