from app.models.knowledge_models import (
    KnowledgeModel,
    Fact
)

from app.testcase_generator.accuracy_generator import (
    AccuracyGenerator
)


def test_accuracy_generator():

    model = KnowledgeModel(

        facts=[

            Fact(

                subject="Annual Leave",

                predicate="is",

                value="20 days"

            )

        ]

    )

    generator = AccuracyGenerator()

    tests = generator.generate(model)

    assert len(tests) == 1

    assert tests[0].category.value == "Accuracy"

    assert tests[0].question == "What is Annual Leave?"

    assert tests[0].expected_answer == "20 days"