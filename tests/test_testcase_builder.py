from app.models.question_models import GeneratedQuestion
from app.testcase_generator.testcase_builder import TestCaseBuilder


def test_builder():

    builder = TestCaseBuilder()

    question = GeneratedQuestion(
        question="How many annual leave days?",
        expected_answer="20 days",
        difficulty="Easy",
        category="Accuracy",
        reference="Leave Policy",
    )

    testcase = builder.build(question)

    assert testcase.question == "How many annual leave days?"
    assert testcase.expected_answer == "20 days"
    assert testcase.category.value == "Accuracy"