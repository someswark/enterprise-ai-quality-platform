from app.providers.mock_provider import MockProvider


def test_mock_provider():

    provider = MockProvider()

    answer = provider.generate_answer(
        "How many Annual Leave days?"
    )

    assert answer == "20 days"