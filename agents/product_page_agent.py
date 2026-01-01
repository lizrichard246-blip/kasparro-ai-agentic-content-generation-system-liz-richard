from agents.base_agent import BaseAgent
from logic_blocks.content_blocks import benefits_block, usage_block, price_block

class ProductPageAgent(BaseAgent):
    def handle(self, task):
        product = task["product"]

        return {
            "name": product["name"],
            "description": benefits_block(product),
            "usage": usage_block(product),
            "price": price_block(product)
        }
