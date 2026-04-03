from flask import Blueprint, jsonify, request
import requests

gateway_blueprint = Blueprint('gateway', __name__)

SERVICES = {
    'menu': 'http://localhost:8001',
    'orders': 'http://localhost:8002',
    'kitchen': 'http://localhost:8003',
    'tables': 'http://localhost:8005'
}

def proxy_request(service_name, path):
    url = f"{SERVICES[service_name]}/{path}"
    try:
        response = requests.request(
            method=request.method,
            url=url,
            headers={key: value for (key, value) in request.headers if key != 'Host'},
            data=request.get_data(),
            cookies=request.cookies,
            allow_redirects=False)
        return (response.content, response.status_code, response.headers.items())
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Service {service_name} unreachable", "message": str(e)}), 503

# Proxy routes
@gateway_blueprint.route('/menu', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE'])
@gateway_blueprint.route('/menu/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def menu_proxy(path):
    """Proxy Menu Service"""
    return proxy_request('menu', f"menu/{path}" if path else "menu")

@gateway_blueprint.route('/orders', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE'])
@gateway_blueprint.route('/orders/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def orders_proxy(path):
    """Proxy Order Service"""
    return proxy_request('orders', f"orders/{path}" if path else "orders")

@gateway_blueprint.route('/kitchen', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE'])
@gateway_blueprint.route('/kitchen/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def kitchen_proxy(path):
    """Proxy Kitchen Service"""
    return proxy_request('kitchen', f"kitchen/{path}" if path else "kitchen")

@gateway_blueprint.route('/tables', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE'])
@gateway_blueprint.route('/tables/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def tables_proxy(path):
    """Proxy Table Service"""
    return proxy_request('tables', f"tables/{path}" if path else "tables")

# Aggregation Endpoint
@gateway_blueprint.route('/bill-summary/<int:order_id>', methods=['GET'])
def get_bill_summary(order_id):
    """
    Get consolidated billing summary for an order
    ---
    parameters:
      - name: order_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Consolidated bill summary
      404:
        description: Order not found
      503:
        description: Microservice unreachable
    """
    try:
        # 1. Fetch Order Details
        order_resp = requests.get(f"{SERVICES['orders']}/orders/{order_id}")
        if order_resp.status_code != 200:
            return jsonify({"error": "Order not found"}), 404
        order = order_resp.json()

        # 2. Fetch Menu Details to enrich items
        menu_resp = requests.get(f"{SERVICES['menu']}/menu")
        if menu_resp.status_code != 200:
            return jsonify({"error": "Menu Service unreachable"}), 503
        menu = {item['id']: item for item in menu_resp.json()}

        # 3. Combine Data
        bill_items = []
        total_calculated = 0
        for item in order['items']:
            menu_item = menu.get(item['id'])
            if menu_item:
                subtotal = menu_item['price'] * item['quantity']
                bill_items.append({
                    "name": menu_item['name'],
                    "quantity": item['quantity'],
                    "price_per_unit": menu_item['price'],
                    "subtotal": round(subtotal, 2)
                })
                total_calculated += subtotal
        
        summary = {
            "order_id": order_id,
            "table_id": order.get('table_id'),
            "items": bill_items,
            "total_bill": round(total_calculated, 2),
            "status": order.get('status')
        }
        return jsonify(summary), 200

    except requests.exceptions.RequestException as e:
        return jsonify({"error": "Failed to aggregate data", "message": str(e)}), 503
