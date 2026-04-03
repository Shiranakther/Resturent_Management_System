from flask import Blueprint, jsonify, request
from models import get_all_menu_items, add_menu_item, update_menu_item, delete_menu_item

menu_blueprint = Blueprint('menu', __name__)

@menu_blueprint.route('/menu', methods=['GET'])
def get_menu():
    """
    Get all menu items
    ---
    responses:
      200:
        description: A list of menu items
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              name:
                type: string
              category:
                type: string
              price:
                type: number
              available:
                type: boolean
    """
    return jsonify(get_all_menu_items()), 200

@menu_blueprint.route('/menu/add', methods=['POST'])
def add_item():
    """
    Add a new menu item
    ---
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            id:
              type: integer
            name:
              type: string
            category:
              type: string
            price:
              type: number
            available:
              type: boolean
    responses:
      201:
        description: Item added successfully
    """
    data = request.get_json()
    item = add_menu_item(data)
    return jsonify(item), 201

@menu_blueprint.route('/menu/update/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    """
    Update a menu item
    ---
    parameters:
      - name: item_id
        in: path
        type: integer
        required: true
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            name:
              type: string
            category:
              type: string
            price:
              type: number
            available:
              type: boolean
    responses:
      200:
        description: Item updated successfully
      404:
        description: Item not found
    """
    data = request.get_json()
    item = update_menu_item(item_id, data)
    if item:
        return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404

@menu_blueprint.route('/menu/delete/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    """
    Delete a menu item
    ---
    parameters:
      - name: item_id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Item deleted successfully
      404:
        description: Item not found
    """
    if delete_menu_item(item_id):
        return jsonify({"message": "Item deleted"}), 200
    return jsonify({"error": "Item not found"}), 404
