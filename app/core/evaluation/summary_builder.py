from app.models.assessment_models import AssessmentSummary


class SummaryBuilder:

    def build(self, evaluation_results):

        total = len(evaluation_results)

        passed = len(
            [
                r
                for r in evaluation_results
                if r.status.value == "PASS"
            ]
        )

        failed = total - passed

        score = (
            passed / total * 100
            if total
            else 0
        )

        return AssessmentSummary(
            total_tests=total,
            passed=passed,
            failed=failed,
            accuracy_score=score,
        )