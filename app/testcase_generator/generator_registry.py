from app.testcase_generator.accuracy_generator import AccuracyGenerator


class GeneratorRegistry:
    """
    Registry of all enabled test case generators.
    """

    def __init__(self):

        self._generators = [
            AccuracyGenerator(),
        ]

    def get_generators(self):
        return self._generators