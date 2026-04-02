from pathlib import Path
from pydantic import BaseModel, field_validator


class FilePathModel(BaseModel):
    """
    Pydantic model for strict file path validation.
    """

    path: str

    @field_validator("path")
    @classmethod
    def validate_path(cls, value: str) -> str:
        p = Path(value)

        if not p.exists():
            raise ValueError(f"Path does not exist: {value}")

        if not p.is_file():
            raise ValueError(f"Path is not a file: {value}")

        return value