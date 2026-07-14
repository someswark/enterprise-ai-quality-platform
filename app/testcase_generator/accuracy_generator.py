from app.template_engine.template_engine import TemplateEngine
from app.testcase_generator.testcase_builder import TestCaseBuilder
from app.testcase_generator.base_generator import BaseGenerator



#class AccuracyGenerator:   
class AccuracyGenerator(BaseGenerator):

    def __init__(self):

        self.template_engine = TemplateEngine()

        self.builder = TestCaseBuilder()

    def generate(self, knowledge_model):

        testcases = []

        for fact in knowledge_model.facts:

            questions = self.template_engine.generate_accuracy_questions(
                fact
            )

            for question in questions:

                testcases.append(
                    self.builder.build(question)
                )

        return testcases