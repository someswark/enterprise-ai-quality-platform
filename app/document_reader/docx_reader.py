from docx import Document

from .base_reader import BaseDocumentReader


class DOCXReader(BaseDocumentReader):

    def read(self, file_path: str) -> str:

        doc = Document(file_path)

        return "\n".join(
            para.text
            for para in doc.paragraphs
            if para.text.strip()
        )