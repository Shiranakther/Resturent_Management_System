# In-memory storage for order status
kitchen_orders = []

def get_pending_orders():
    return [order for order in kitchen_orders if order['status'] != 'Ready']

def add_kitchen_order(order):
    kitchen_orders.append(order)
    return order

def update_kitchen_status(order_id, status):
    for order in kitchen_orders:
        if order['order_id'] == order_id:
            order['status'] = status
            return order
    return None
