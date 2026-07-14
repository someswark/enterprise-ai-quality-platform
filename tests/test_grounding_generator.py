from app.models.knowledge_models import Fact, KnowledgeModel
from app.testcase_generator.grounding_generator import GroundingGenerator


def test_grounding_generator():

    model = KnowledgeModel(

        facts=[

            Fact(

                subject="Annual Leave",

                predicate="is",

                value="20 days",

                source_section="Leave Policy",

            )

        ]

    )

    generator = GroundingGenerator()

    tests = generator.generate(model)

    assert len(tests) == 3

    assert tests[0].category.value == "Grounding"

    assert tests[0].expected_answer == "Leave Policy"

    assert tests[0].reference_section == "Leave Policy"