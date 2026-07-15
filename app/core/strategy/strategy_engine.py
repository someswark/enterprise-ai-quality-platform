from app.models.strategy_models import (
    AssessmentStrategy,
    StrategyItem,
    StrategyType,
)


class StrategyEngine:

    def generate(self, knowledge_model):

        items = []

        fact_count = len(knowledge_model.facts)

        if fact_count > 0:

            items.append(
                StrategyItem(
                    strategy=StrategyType.ACCURACY,
                    enabled=True,
                    test_count=fact_count * 5,
                    reason="Facts detected in document.",
                )
            )

            items.append(
                StrategyItem(
                    strategy=StrategyType.GROUNDING,
                    enabled=True,
                    test_count=fact_count * 3,
                    reason="Grounding required for factual answers.",
                )
            )

            items.append(
                StrategyItem(
                    strategy=StrategyType.HALLUCINATION,
                    enabled=True,
                    test_count=max(5, fact_count),
                    reason="Negative testing required.",
                )
            )

        return AssessmentStrategy(items=items)