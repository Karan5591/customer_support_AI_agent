from langchain.tools import tool

@tool
def refund_policy(query: str) -> str:
    """
    Refund policy of the company regarding the products
    """
    return """
    Our refund policy:
    - Items can be returned within 30 days
    - Product must be unused
    - Refund processed within 5 business days
    """