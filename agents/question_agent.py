from agents.base_agent import BaseAgent

class QuestionAgent(BaseAgent):
    def handle(self, task):
        product = task["product"]

        return [
            "What is " + product["name"] + "?",
            "Who should use this product?",
            "Is it safe for sensitive skin?",
            "How should it be applied?",
            "What are the benefits?",
            "What ingredients does it contain?",
            "Is it suitable for oily skin?",
            "Can it be used daily?",
            "Does it fade dark spots?",
            "What is the price?",
            "When should it be applied?",
            "Are there any side effects?",
            "Should sunscreen be used after?",
            "How long does one bottle last?",
            "Is this product worth buying?"
        ]
