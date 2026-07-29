from pathlib import Path
import fitz
from docx import Document


class ResumeParser:

    def parse(self, file_path: str):

        path = Path(file_path)

        extension = path.suffix.lower()

        if extension == ".pdf":
            return self._parse_pdf(path)

        elif extension == ".docx":
            return self._parse_docx(path)

        elif extension == ".txt":
            return path.read_text()

        raise ValueError("Unsupported format.")

    def _parse_pdf(self, path: Path):

        text = ""

        document = fitz.open(path)

        for page in document:

            text += page.get_text()

        return text

    def _parse_docx(self, path: Path):

        document = Document(path)

        paragraphs = []

        for paragraph in document.paragraphs:

            paragraphs.append(
                paragraph.text
            )

        return "\n".join(paragraphs)