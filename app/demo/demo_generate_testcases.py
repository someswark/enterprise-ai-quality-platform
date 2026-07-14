from app.document_reader.factory import DocumentReaderFactory
from app.document_analyzer.document_analyzer import DocumentAnalyzer
from app.knowledge.knowledge_extractor import KnowledgeExtractor
from app.testcase_generator.generator_registry import GeneratorRegistry


FILE = "sample_documents/sample.pdf"


def main():

    print("=" * 80)
    print("Enterprise AI Quality Assessment Platform")
    print("=" * 80)

    reader = DocumentReaderFactory.get_reader(FILE)

    text = reader.read(FILE)

    analyzer = DocumentAnalyzer()

    document = analyzer.analyze(FILE, text)

    extractor = KnowledgeExtractor()

    knowledge = extractor.extract(document)

    registry = GeneratorRegistry()

    total = 0

    for generator in registry.get_generators():

        print("\n")
        print("=" * 80)
        print(generator.__class__.__name__)
        print("=" * 80)

        tests = generator.generate(knowledge)

        print(f"Generated {len(tests)} test cases\n")

        total += len(tests)

        for i, test in enumerate(tests, start=1):

            print(f"{i}. [{test.category.value}]")
            print(f"Question : {test.question}")
            print(f"Expected : {test.expected_answer}")
            print(f"Reference: {test.reference_section}")
            print("-" * 60)

    print("\n")
    print("=" * 80)
    print(f"TOTAL TEST CASES : {total}")
    print("=" * 80)


if __name__ == "__main__":
    main()