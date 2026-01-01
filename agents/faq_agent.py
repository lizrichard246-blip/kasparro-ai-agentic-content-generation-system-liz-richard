from agents.base_agent import BaseAgent
from templates.faq_template import faq_template

class FAQAgent(BaseAgent):
    def handle(self, task):
        questions = task["questions"]
        product = task["product"]

        qa = []
        for q in questions[:5]:
            qa.append({
                "question": q,
                "answer": f"{product['name']} helps with {', '.join(product['benefits'])}."
            })

        return faq_template(qa)
