from app.models.knowledge_models import (
    Fact,
    KnowledgeModel,
)

from app.strategy_engine.strategy_engine import (
    StrategyEngine,
)


def test_strategy_generation():

    model = KnowledgeModel(

        facts=[
            Fact(
                subject="Annual Leave",
                predicate="is",
                value="20 days",
            ),
            Fact(
                subject="Sick Leave",
                predicate="is",
                value="10 days",
            ),
        ]

    )

    engine = StrategyEngine()

    strategy = engine.generate(model)

    assert len(strategy.items) == 3

    assert strategy.items[0].test_count == 10

    assert strategy.items[1].test_count == 6