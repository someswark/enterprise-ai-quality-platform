from abc import ABC, abstractmethod


class BaseDocumentReader(ABC):

    @abstractmethod
    def read(self, file_path: str) -> str:
        """Extract plain text from document."""
        pass
