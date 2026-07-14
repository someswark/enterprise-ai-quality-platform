from app.testcase_generator.generator_registry import (
    GeneratorRegistry
)


def test_registry():

    registry = GeneratorRegistry()

    generators = registry.get_generators()

    assert len(generators) == 1

    assert generators[0].__class__.__name__ == "AccuracyGenerator"