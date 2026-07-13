import re

from app.models.knowledge_models import Fact


class FactExtractor:
    """
    Extract simple factual statements from document sections.

    Example:
        Annual leave is 20 days.
        Sick leave equals 10 days.
    """

    PATTERNS = [
        r"(.+?)\s+is\s+(.+)",
        r"(.+?)\s+equals\s+(.+)",
    ]

    def extract(self, text: str) -> list[Fact]:

        facts = []

        for line in text.splitlines():

            line = line.strip()

            if not line:
                continue

            for pattern in self.PATTERNS:

                match = re.match(pattern, line, flags=re.IGNORECASE)

                if match:

                    facts.append(
                        Fact(
                            subject=match.group(1).strip(),
                            predicate="is",
                            value=match.group(2).strip(),
                        )
                    )

                    break

        return facts