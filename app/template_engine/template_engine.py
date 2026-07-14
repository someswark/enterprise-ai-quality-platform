from app.template_engine.template_repository import (
    TemplateRepository
)
from app.models.question_models import GeneratedQuestion

from app.models.question_models import GeneratedQuestion
from app.template_engine.grounding_templates import (
    GROUNDING_TEMPLATES,
)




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
   
   
   
    def generate_grounding_questions(self, fact):

        questions = []

        for template in GROUNDING_TEMPLATES:

            questions.append(

                GeneratedQuestion(

                    question=template.format(
                        subject=fact.subject
                    ),

                    expected_answer=fact.source_section,

                    difficulty="Easy",

                    category="Grounding",

                    reference=fact.source_section,

                )

            )

        return questions