# In-memory storage for menu items
menu_items = [
    {"id": 1, "name": "Burger", "category": "Fast Food", "price": 5.99, "available": True},
    {"id": 2, "name": "Pizza", "category": "Fast Food", "price": 8.99, "available": True},
    {"id": 3, "name": "Salad", "category": "Healthy", "price": 4.99, "available": True}
]

def get_all_menu_items():
    return menu_items

def add_menu_item(item):
    menu_items.append(item)
    return item

def update_menu_item(item_id, updated_data):
    for item in menu_items:
        if item["id"] == item_id:
            item.update(updated_data)
            return item
    return None

def delete_menu_item(item_id):
    global menu_items
    initial_len = len(menu_items)
    menu_items = [item for item in menu_items if item["id"] != item_id]
    return len(menu_items) < initial_len
