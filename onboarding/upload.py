from pathlib import Path
from uuid import uuid4
import shutil
from typing import Union


class UploadManager:
    """
    Handles uploading and storing user documents.
    """

    ALLOWED_EXTENSIONS = {
        ".pdf",
        ".docx",
        ".doc",
        ".txt"
    }

    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

    def __init__(self, upload_directory: Union[str, Path]):

        self.upload_directory = Path(upload_directory)

        self.upload_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    def validate(self, file_path: Path):

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if file_path.suffix.lower() not in self.ALLOWED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file type: {file_path.suffix}"
            )

        size = file_path.stat().st_size

        if size > self.MAX_FILE_SIZE:
            raise ValueError("File exceeds maximum size.")

    def save(self, file_path: Union[str, Path]):

        source = Path(file_path)

        self.validate(source)

        filename = f"{uuid4()}{source.suffix}"

        destination = self.upload_directory / filename

        shutil.copy2(source, destination)

        return destination