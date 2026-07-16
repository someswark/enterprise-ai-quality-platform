from app.providers.base_provider import BaseProvider


class MockProvider(BaseProvider):

    def generate_answer(
        self,
        question: str,
        context=None,
    ) -> str:

        question = question.lower()

        if "annual leave" in question:
            return "20 days"

        if "password" in question:
            return (
                "Passwords must contain at least "
                "12 characters."
            )

        if "ai demo corp" in question:
            return (
                "A fictional technology company "
                "used for demonstrations."
            )

        return "I don't know"