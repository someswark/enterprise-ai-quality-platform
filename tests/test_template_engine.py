from app.models.knowledge_models import Fact
from app.template_engine.template_engine import TemplateEngine


def test_accuracy_templates():

    engine = TemplateEngine()

    fact = Fact(
        subject="Annual Leave",
        predicate="is",
        value="20 days"
    )

    questions = engine.generate_accuracy_questions(
        fact
    )

    assert questions[0].question == "What is Annual Leave?"

    assert questions[0].expected_answer == "20 days"

    assert questions[0].category == "Accuracy"

    assert questions[1].question == "How many Annual Leave?"

    assert questions[4].question == "Is Annual Leave 20 days?"