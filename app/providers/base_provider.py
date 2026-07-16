from abc import ABC, abstractmethod


class BaseProvider(ABC):

    @abstractmethod
    def generate_answer(
        self,
        question: str,
        context=None,
    ) -> str:
        """
        Generate an answer for a question.
        """
        pass