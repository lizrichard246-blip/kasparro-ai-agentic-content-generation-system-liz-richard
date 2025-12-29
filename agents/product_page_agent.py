from logic_blocks.content_blocks import benefits_block, usage_block, price_block

def generate_product_page(product):
    return {
        "name": product["name"],
        "description": benefits_block(product),
        "usage": usage_block(product),
        "price": price_block(product)
    }
