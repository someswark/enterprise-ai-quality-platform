from abc import ABC, abstractmethod

from app.models.knowledge_models import KnowledgeModel
from app.models.testcase_models import EvaluationTestCase


class BaseGenerator(ABC):

    @abstractmethod
    def generate(
        self,
        knowledge_model: KnowledgeModel,
    ) -> list[EvaluationTestCase]:
        """Generate evaluation test cases."""
        raise NotImplementedError