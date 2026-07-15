from app.ingestion.analyzers.document_analyzer import DocumentAnalyzer
from app.ingestion.knowledge.knowledge_extractor import KnowledgeExtractor


def test_fact_extraction():

    sample = """
Employee Policy

Annual leave is 20 days.
Sick leave is 10 days.
"""

    analyzer = DocumentAnalyzer()

    document = analyzer.analyze("policy.pdf", sample)

    extractor = KnowledgeExtractor()

    model = extractor.extract(document)

    assert len(model.facts) == 2

    assert model.facts[0].subject == "Annual leave"

    assert model.facts[0].value == "20 days."
    
    assert model.facts[0].source_section == "Employee Policy"
    assert model.facts[0].document_name == "policy.pdf"
