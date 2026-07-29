from pathlib import Path


class ResumeParser:

    def parse(self, file_path: str):

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        extension = path.suffix.lower()

        if extension == ".pdf":
            return self._parse_pdf(path)

        elif extension == ".docx":
            return self._parse_docx(path)

        elif extension == ".txt":
            return path.read_text(encoding="utf-8", errors="ignore")

        raise ValueError(f"Unsupported format: {extension}")

    def _parse_pdf(self, path: Path):

        try:
            import fitz
        except ImportError:
            raise ImportError(
                "PyMuPDF (fitz) is required for PDF parsing. Install it using 'pip install PyMuPDF'."
            )

        text = ""

        with fitz.open(path) as document:

            for page in document:

                text += page.get_text()

        return text

    def _parse_docx(self, path: Path):

        try:
            from docx import Document
        except ImportError:
            raise ImportError(
                "python-docx is required for DOCX parsing. Install it using 'pip install python-docx'."
            )

        document = Document(path)

        paragraphs = []

        for paragraph in document.paragraphs:

            paragraphs.append(
                paragraph.text
            )

        return "\n".join(paragraphs)

