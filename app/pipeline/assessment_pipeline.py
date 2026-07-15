from app.ingestion.readers.factory import DocumentReaderFactory
#from app.document_analyzer.document_analyzer import DocumentAnalyzer
from app.ingestion.analyzers.document_analyzer import DocumentAnalyzer
#from app.knowledge.knowledge_extractor import KnowledgeExtractor
from app.ingestion.knowledge.knowledge_extractor import KnowledgeExtractor
from app.strategy_engine.strategy_engine import StrategyEngine
from app.testcase_generator.accuracy_generator import AccuracyGenerator
from app.testcase_generator.generator_registry import (
    GeneratorRegistry
)


class AssessmentPipeline:

    def run(self, file_path: str):

        reader = DocumentReaderFactory.get_reader(file_path)

        text = reader.read(file_path)

        analyzer = DocumentAnalyzer()

        document = analyzer.analyze(file_path, text)

        extractor = KnowledgeExtractor()

        knowledge = extractor.extract(document)

        strategy = StrategyEngine().generate(knowledge)

        registry = GeneratorRegistry()

        tests = []

        for generator in registry.get_generators():
            tests.extend(
                generator.generate(knowledge)
            )

        return {
            "document": document,
            "knowledge": knowledge,
            "strategy": strategy,
            "tests": tests
        }