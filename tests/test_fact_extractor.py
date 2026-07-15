from app.ingestion.knowledge.fact_extractor import FactExtractor


def test_fact_extraction():

    extractor = FactExtractor()

    text = """
Annual leave is 20 days.
Sick leave equals 10 days.
"""

    facts = extractor.extract(text=text,section_name="Leave Policy",page_number=1,document_name="policy.pdf",)

    assert facts[0].source_section == "Leave Policy"
    assert facts[0].page_number == 1
    assert facts[0].document_name == "policy.pdf"
    assert facts[0].id is not None
