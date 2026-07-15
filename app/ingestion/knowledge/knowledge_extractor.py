from app.models.knowledge_models import KnowledgeModel
from app.ingestion.knowledge.fact_extractor import FactExtractor


class KnowledgeExtractor:

    def __init__(self):
        self.fact_extractor = FactExtractor()

    def extract(self, document):

        model = KnowledgeModel()

        for section in document.sections:
            print(section.title)
            print(section.page_number)

            model.facts.extend(
                self.fact_extractor.extract(
                    text=section.content,
                    section_name=section.title,
                    page_number=section.page_number,
                    document_name=document.filename,
                )
            )

        return model