from app.testcase_generator.accuracy_generator import AccuracyGenerator
from app.testcase_generator.grounding_generator import GroundingGenerator


class GeneratorRegistry:
    """
    Registry of all enabled test case generators.
    """

    def __init__(self):

        self._generators = [
            AccuracyGenerator(),
            GroundingGenerator(),
        ]

    def get_generators(self):
        return self._generators