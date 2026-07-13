from app.document_analyzer.document_analyzer import (
    DocumentAnalyzer
)


def test_document_analyzer():

    sample = """
Leave Policy

Employees receive 20 days annual leave.

Expense Policy

Manager approval required.

"""

    analyzer = DocumentAnalyzer()

    document = analyzer.analyze(
        "policy.pdf",
        sample
    )

    assert len(document.sections) == 2

    assert document.sections[0].title == "Leave Policy"

    assert "20 days" in document.sections[0].content