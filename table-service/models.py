# In-memory storage for tables
tables = [
    {"table_id": 1, "status": "Available"},
    {"table_id": 2, "status": "Occupied"},
    {"table_id": 3, "status": "Dirty"},
    {"table_id": 4, "status": "Available"}
]

def get_all_tables():
    return tables

def update_table_status(table_id, status):
    for table in tables:
        if table["table_id"] == table_id:
            table["status"] = status
            return table
    return None
