from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """
    Base interface for all AI providers.
    """

    @abstractmethod
    def ask(self, question: str) -> str:
        pass