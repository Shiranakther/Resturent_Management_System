# Smart Restaurant "Quick-Order" System

A production-quality microservices backend system built with Python Flask and Flasgger.

## Architecture
- **API Gateway (Port 8000)**: Single entry point, routes traffic, and provides aggregated billing.
- **Menu Service (Port 8001)**: Manages food items.
- **Order Service (Port 8002)**: Handles order placement and history.
- **Kitchen Service (Port 8003)**: Manages cooking workflow (FIFO).
- **Table Service (Port 8004)**: Tracks table statuses.

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Microservices**:
   Open 5 terminal windows and run each service:
   
   - **Terminal 1 (Menu)**:
     ```bash
     python menu-service/app.py
     ```
   - **Terminal 2 (Order)**:
     ```bash
     python order-service/app.py
     ```
   - **Terminal 3 (Kitchen)**:
     ```bash
     python kitchen-service/app.py
     ```
   - **Terminal 4 (Table)**:
     ```bash
     python table-service/app.py
     ```
   - **Terminal 5 (API Gateway)**:
     ```bash
     python api-gateway/app.py
     ```

## API Documentation (Swagger)
Each service provides its own UI:
- **API Gateway**: [http://localhost:8000/api/](http://localhost:8000/api/)
- **Menu Service**: [http://localhost:8001/api/](http://localhost:8001/api/)
- **Order Service**: [http://localhost:8002/api/](http://localhost:8002/api/)
- **Kitchen Service**: [http://localhost:8003/api/](http://localhost:8003/api/)
- **Table Service**: [http://localhost:8005/api/](http://localhost:8005/api/)

## Example Workflow (Using Gateway)

### 1. View Menu
```bash
curl http://localhost:8000/menu
```

### 2. Check Tables
```bash
curl http://localhost:8000/tables/status
```

### 3. Place an Order
```bash
curl -X POST http://localhost:8000/orders/place \
-H "Content-Type: application/json" \
-d '{"table_id": 1, "items": [{"id": 1, "quantity": 2}, {"id": 2, "quantity": 1}]}'
```

### 4. Check Kitchen Status
```bash
curl http://localhost:8000/kitchen/pending
```

### 5. Get Aggregate Bill
```bash
curl http://localhost:8000/bill-summary/1
```

## Error Handling
- Returns `503 Service Unavailable` if a downstream microservice is down.
- Returns `404 Not Found` for invalid IDs or paths.
