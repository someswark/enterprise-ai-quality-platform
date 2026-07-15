from app.models.question_template_models import QuestionTemplate


class TemplateRepository:

    def accuracy_templates(self):

        return [

            QuestionTemplate(
                id="ACC001",
                template="What is {subject}?",
                difficulty="Easy",
                category="Accuracy"
            ),

            QuestionTemplate(
                id="ACC002",
                template="How many {subject}?",
                difficulty="Easy",
                category="Accuracy"
            ),

            QuestionTemplate(
                id="ACC003",
                template="State the {subject}.",
                difficulty="Medium",
                category="Accuracy"
            ),

            QuestionTemplate(
                id="ACC004",
                template="Explain {subject}.",
                difficulty="Medium",
                category="Accuracy"
            ),

            QuestionTemplate(
                id="ACC005",
                template="Is {subject} {value}?",
                difficulty="Easy",
                category="Accuracy"
            ),

        ]