from app.execution.execution_engine import ExecutionEngine
from app.providers.provider_factory import ProviderFactory


class ExecutionService:

    def execute(
        self,
        testcases,
        provider_name="Mock",
    ):

        provider = ProviderFactory.get_provider(
            provider_name
        )

        engine = ExecutionEngine(provider)

        return engine.execute(testcases)