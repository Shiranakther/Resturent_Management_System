from flask import Blueprint, jsonify, request
import requests
from models import get_all_orders, get_order_by_id, create_order

order_blueprint = Blueprint('order', __name__)

KITCHEN_SERVICE_URL = "http://localhost:8003/kitchen/order"

@order_blueprint.route('/orders/place', methods=['POST'])
def place_order():
    """
    Place a new order
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            table_id:
              type: integer
            items:
              type: array
              items:
                type: object
                properties:
                  id:
                    type: integer
                  quantity:
                    type: integer
            total_price:
              type: number
    responses:
      201:
        description: Order placed successfully
      500:
        description: Failed to notify Kitchen Service
    """
    data = request.get_json()
    data['status'] = 'Received'
    order = create_order(data)
    
    # Notify Kitchen Service
    try:
        kitchen_data = {
            "order_id": order['id'],
            "items": order['items'],
            "status": "Received"
        }
        response = requests.post(KITCHEN_SERVICE_URL, json=kitchen_data)
        if response.status_code == 201:
            return jsonify(order), 201
        else:
            return jsonify({"error": "Failed to notify Kitchen Service", "details": response.text}), 500
    except requests.exceptions.RequestException as e:
        return jsonify({"error": "Kitchen Service unreachable", "message": str(e)}), 500

@order_blueprint.route('/orders', methods=['GET'])
def get_orders():
    """
    Get all order history
    ---
    responses:
      200:
        description: List of orders
    """
    return jsonify(get_all_orders()), 200

@order_blueprint.route('/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    """
    Get specific order details
    ---
    parameters:
      - name: order_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Order details
      404:
        description: Order not found
    """
    order = get_order_by_id(order_id)
    if order:
        return jsonify(order), 200
    return jsonify({"error": "Order not found"}), 404
