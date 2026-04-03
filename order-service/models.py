# In-memory storage for orders
orders = []

def get_all_orders():
    return orders

def get_order_by_id(order_id):
    for order in orders:
        if order['id'] == order_id:
            return order
    return None

def create_order(order_data):
    # Calculate a simple ID if not provided
    if 'id' not in order_data:
        order_data['id'] = len(orders) + 1
    orders.append(order_data)
    return order_data
