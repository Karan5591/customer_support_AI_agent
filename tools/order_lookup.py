import json
from langchain.tools import tool

@tool
def order_lookup(order_id: str)-> str:
    """
    Look up order status using Order ID
    """
    with open("data/orders.json") as f:
        orders = json.load(f)
    
    if order_id in orders:
        order = orders[order_id]
        return f"Order {order_id} is {order['status']} for {order['item']}"
    return "Order not found."