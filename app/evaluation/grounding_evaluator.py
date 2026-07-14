class GroundingEvaluator:

    def evaluate(
        self,
        testcase,
        execution_result,
    ):

        if not execution_result.retrieved_chunks:
            return False

        for chunk in execution_result.retrieved_chunks:

            if (
                chunk.section
                == testcase.reference_section
            ):
                return True

        return False