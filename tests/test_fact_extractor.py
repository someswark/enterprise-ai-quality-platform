from app.knowledge.fact_extractor import FactExtractor


def test_fact_extraction():

    extractor = FactExtractor()

    text = """
Annual leave is 20 days.
Sick leave equals 10 days.
"""

    facts = extractor.extract(text)

    assert len(facts) == 2

    assert facts[0].subject == "Annual leave"

    assert facts[1].value == "10 days."