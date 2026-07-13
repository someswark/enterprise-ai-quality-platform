from app.run_manager.run_manager import RunManager

from app.models.knowledge_models import KnowledgeModel


def test_create_run():

    manager = RunManager()

    run = manager.create_run(
        "employee_policy.pdf",
        KnowledgeModel()
    )

    assert run.document_name == "employee_policy.pdf"

    assert len(run.testcases) == 0

    assert len(run.results) == 0