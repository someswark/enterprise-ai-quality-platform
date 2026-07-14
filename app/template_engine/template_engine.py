from app.template_engine.template_repository import (
    TemplateRepository
)
from app.models.question_models import GeneratedQuestion


class TemplateEngine:

    def __init__(self):

        self.repository = TemplateRepository()

    def generate_accuracy_questions(self, fact):

        questions = []

        for template in self.repository.accuracy_templates():

            question = template.template

            question = question.replace(
                "{subject}",
                fact.subject
            )

            question = question.replace(
                "{value}",
                fact.value
            )

            #questions.append(question)
            questions.append(
            GeneratedQuestion(
            question=question,
            expected_answer=fact.value,
            difficulty=template.difficulty,
            category=template.category,
            reference=fact.subject,
        )
)
            
            
            

        return questions