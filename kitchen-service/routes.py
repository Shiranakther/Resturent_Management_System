from flask import Blueprint, jsonify, request
from models import get_pending_orders, add_kitchen_order, update_kitchen_status

kitchen_blueprint = Blueprint('kitchen', __name__)

@kitchen_blueprint.route('/kitchen/order', methods=['POST'])
def receive_order():
    """
    Receive a new order from the Order Service
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            order_id:
              type: integer
            items:
              type: array
              items:
                type: object
            status:
              type: string
    responses:
      201:
        description: Order received in kitchen
    """
    data = request.get_json()
    order = add_kitchen_order(data)
    return jsonify(order), 201

@kitchen_blueprint.route('/kitchen/pending', methods=['GET'])
def get_pending():
    """
    Get all pending orders in the kitchen
    ---
    responses:
      200:
        description: List of pending orders
    """
    return jsonify(get_pending_orders()), 200

@kitchen_blueprint.route('/kitchen/update-status/<int:order_id>', methods=['PATCH'])
def update_status(order_id):
    """
    Update the cooking status of an order
    ---
    parameters:
      - name: order_id
        in: path
        type: integer
        required: true
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            status:
              type: string
              enum: [Received, Cooking, Ready]
    responses:
      200:
        description: Status updated successfully
      404:
        description: Order not found
    """
    data = request.get_json()
    order = update_kitchen_status(order_id, data['status'])
    if order:
        return jsonify(order), 200
    return jsonify({"error": "Order not found"}), 404
