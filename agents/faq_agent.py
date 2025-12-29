from templates.faq_template import faq_template

def generate_faq(questions, product):
    qa = []

    for q in questions[:5]:
        qa.append({
            "question": q,
            "answer": f"{product['name']} helps with {', '.join(product['benefits'])}."
        })

    return faq_template(qa)
