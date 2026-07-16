from app.providers.mock_provider import MockProvider


class ProviderFactory:

    @staticmethod
    def get_provider(provider_name: str):

        provider_name = provider_name.lower()

        if provider_name == "mock":
            return MockProvider()

        raise ValueError(
            f"Unsupported provider : {provider_name}"
        )