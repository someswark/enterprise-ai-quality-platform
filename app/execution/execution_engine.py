from app.models.execution_models import ExecutionResult


class ExecutionEngine:

    def __init__(
        self,
        provider,
    ):

        self.provider = provider

    def execute(
        self,
        testcases,
    ):

        results = []

        for testcase in testcases:

            actual_answer = (
                self.provider.generate_answer(
                    testcase.question
                )
            )

            results.append(

                
                ExecutionResult(

                    testcase_id=testcase.id,

                    question=testcase.question,

                    expected_answer=testcase.expected_answer,

                    actual_answer=actual_answer,

                )
                
                

            )

        return results