from pathlib import Path

from .pdf_reader import PDFReader
from .docx_reader import DOCXReader


class DocumentReaderFactory:

    @staticmethod
    def get_reader(file_path: str):

        suffix = Path(file_path).suffix.lower()

        if suffix == ".pdf":
            return PDFReader()

        if suffix == ".docx":
            return DOCXReader()

        raise ValueError(f"Unsupported file type: {suffix}")
