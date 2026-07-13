import re


class SemanticSimilarity:

    def normalize(self, text: str) -> str:

        text = text.lower()

        text = re.sub(r"[^\w\s]", "", text)

        return " ".join(text.split())

    def score(
        self,
        expected: str,
        actual: str
    ) -> float:

        expected = self.normalize(expected)

        actual = self.normalize(actual)

        if expected == actual:
            return 1.0

        return 0.0