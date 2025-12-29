import json
from product_data import product_data

from agents.parser_agent import parse_product
from agents.question_agent import generate_questions
from agents.faq_agent import generate_faq
from agents.product_page_agent import generate_product_page
from agents.comparison_agent import generate_comparison

parsed_data = parse_product(product_data)

questions = generate_questions(parsed_data)
faq_page = generate_faq(questions, parsed_data)
product_page = generate_product_page(parsed_data)
comparison_page = generate_comparison(parsed_data)

with open("output/faq.json", "w") as f:
    json.dump(faq_page, f, indent=2)

with open("output/product_page.json", "w") as f:
    json.dump(product_page, f, indent=2)

with open("output/comparison_page.json", "w") as f:
    json.dump(comparison_page, f, indent=2)

print("✅ Output generated successfully")
