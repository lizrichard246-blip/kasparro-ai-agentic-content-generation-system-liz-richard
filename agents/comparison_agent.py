from agents.base_agent import BaseAgent

class ComparisonAgent(BaseAgent):
    def handle(self, task):
        product = task["product"]

        return {
            "product_a": {
                "name": product["name"],
                "price": product["price"]
            },
            "product_b": {
                "name": "RadiantSkin Serum",
                "price": 799
            }
        }
