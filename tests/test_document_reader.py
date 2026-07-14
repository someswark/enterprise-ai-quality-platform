#from app.document_reader.factory import DocumentReaderFactory
from app.ingestion.readers.factory import DocumentReaderFactory


def test_pdf_reader():
    pdf_path = "sample_documents/sample.pdf"

    reader = DocumentReaderFactory.get_reader(pdf_path)

    text = reader.read(pdf_path)

    print(text[:500])

    assert len(text) > 0
