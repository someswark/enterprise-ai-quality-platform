from app.providers.mock_provider import MockProvider
from app.providers.provider_factory import ProviderFactory


def test_provider_factory():

    provider = ProviderFactory.get_provider(
        "Mock"
    )

    assert isinstance(
        provider,
        MockProvider,
    )