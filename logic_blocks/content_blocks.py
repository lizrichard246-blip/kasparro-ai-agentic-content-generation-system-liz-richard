def benefits_block(product):
    return ", ".join(product["benefits"])

def usage_block(product):
    return product["usage"]

def price_block(product):
    return f"₹{product['price']}"
