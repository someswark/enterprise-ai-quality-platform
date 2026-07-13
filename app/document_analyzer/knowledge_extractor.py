from app.models.knowledge_models import (
    Fact,
    KnowledgeModel
)


class KnowledgeExtractor:

    def extract(self, document):

        model = KnowledgeModel()

        for section in document.sections:

            for line in section.content.split("\n"):

                line = line.strip()

                if not line:
                    continue

                if " is " in line:

                    left, right = line.split(" is ", 1)

                    model.facts.append(
                        Fact(
                            subject=left.strip(),
                            predicate="is",
                            value=right.strip()
                        )
                    )

        return model