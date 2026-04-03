from flask import Blueprint, jsonify, request
from models import get_all_tables, update_table_status

table_blueprint = Blueprint('table', __name__)

@table_blueprint.route('/tables/status', methods=['GET'])
def get_tables():
    """
    Get status of all tables
    ---
    responses:
      200:
        description: List of tables and their status
        schema:
          type: array
          items:
            type: object
            properties:
              table_id:
                type: integer
              status:
                type: string
                enum: [Available, Occupied, Dirty]
    """
    return jsonify(get_all_tables()), 200

@table_blueprint.route('/tables/assign', methods=['POST'])
def assign_table():
    """
    Assign a table to a customer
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
            status:
              type: string
              enum: [Available, Occupied, Dirty]
    responses:
      200:
        description: Table assigned successfully
      404:
        description: Table not found
    """
    data = request.get_json()
    table = update_table_status(data['table_id'], data['status'])
    if table:
        return jsonify(table), 200
    return jsonify({"error": "Table not found"}), 404
