from langchain.tools import tool
import json

@tool
def product_info(product_name: str)-> str:
    """
    Provide the information about the product
    """

    with open("data/products.json") as f:
        products = json.load(f)

    product_name = product_name.lower()
    if product_name in products:
        return products[product_name]
    return "Product not found."