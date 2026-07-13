from app.models.knowledge_models import KnowledgeModel
from app.knowledge.fact_extractor import FactExtractor


class KnowledgeExtractor:

    def __init__(self):

        self.fact_extractor = FactExtractor()

    def extract(self, document):

        model = KnowledgeModel()

        for section in document.sections:

            model.facts.extend(
                self.fact_extractor.extract(section.content)
            )

        return model