import json
from product_data import product_data
from orchestrator import Orchestrator

from agents.parser_agent import ParserAgent
from agents.question_agent import QuestionAgent
from agents.faq_agent import FAQAgent
from agents.product_page_agent import ProductPageAgent
from agents.comparison_agent import ComparisonAgent

# Create orchestrator
orchestrator = Orchestrator()

# Register agents
parser_agent = ParserAgent("PARSER_AGENT")
question_agent = QuestionAgent("QUESTION_AGENT")
faq_agent = FAQAgent("FAQ_AGENT")
product_agent = ProductPageAgent("PRODUCT_AGENT")
comparison_agent = ComparisonAgent("COMPARISON_AGENT")

orchestrator.register_agent(parser_agent)
orchestrator.register_agent(question_agent)
orchestrator.register_agent(faq_agent)
orchestrator.register_agent(product_agent)
orchestrator.register_agent(comparison_agent)

# Agent workflow
parsed_product = orchestrator.send_task(
    "PARSER_AGENT",
    {"product_data": product_data}
)

questions = orchestrator.send_task(
    "QUESTION_AGENT",
    {"product": parsed_product}
)

faq_page = orchestrator.send_task(
    "FAQ_AGENT",
    {"questions": questions, "product": parsed_product}
)

product_page = orchestrator.send_task(
    "PRODUCT_AGENT",
    {"product": parsed_product}
)

comparison_page = orchestrator.send_task(
    "COMPARISON_AGENT",
    {"product": parsed_product}
)

# Save outputs
with open("output/faq.json", "w") as f:
    json.dump(faq_page, f, indent=2)

with open("output/product_page.json", "w") as f:
    json.dump(product_page, f, indent=2)

with open("output/comparison_page.json", "w") as f:
    json.dump(comparison_page, f, indent=2)

print("✅ Agentic system executed successfully")
