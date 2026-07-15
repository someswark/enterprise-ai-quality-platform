from app.models.execution_models import ExecutionResult


class ExecutionEngine:

    def __init__(self, provider):

        self.provider = provider

    def execute(self, testcases):

        results = []

        for testcase in testcases:

            answer = self.provider.ask(
                testcase.question
            )

            results.append(

                ExecutionResult(

                    testcase_id=testcase.id,

                    question=testcase.question,

                    expected_answer=testcase.expected_answer,

                    actual_answer=answer,

                )

            )

        return results