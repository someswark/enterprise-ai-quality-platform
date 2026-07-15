from app.core.providers.base_provider import BaseProvider


class MockProvider(BaseProvider):

    RESPONSES = {

        "What is Annual Leave?": "20 days",

        "How many Annual Leave?": "20 days",

        "State the Annual Leave.": "20 days",

        "Explain Annual Leave.": "Annual Leave is 20 days.",

        "Is Annual Leave 20 days?": "Yes",

    }

    def ask(self, question: str) -> str:

        return self.RESPONSES.get(
            question,
            "Information unavailable."
        )