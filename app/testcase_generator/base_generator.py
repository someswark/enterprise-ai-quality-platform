from abc import ABC, abstractmethod

from app.models.testcase_models import TestCase


class BaseTestGenerator(ABC):

    @abstractmethod
    def generate(self, knowledge_model) -> list[TestCase]:
        pass