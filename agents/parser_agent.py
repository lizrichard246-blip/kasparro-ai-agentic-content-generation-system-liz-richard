from agents.base_agent import BaseAgent

class ParserAgent(BaseAgent):
    def handle(self, task):
        product_data = task["product_data"]
        return product_data
