# Interview Architecture Guide: How It Works

## 1. The "Elevator Pitch"
"I built a backend-focused Auto Spare Parts Management System using **Flask** and **SQLAlchemy**. It follows a **Layered Architecture** to separate concerns. The system handles **User Authentication** (JWT), **Inventory Management**, **Supplier Relations**, and **Atomic Transactions** to ensure data integrity during sales."

---

## 2. The Architecture (The "How")
The project is structured into **4 distinct layers**. This is a standard enterprise pattern often called **Controller-Service-Model**.

### 🏗️ The Layers
1.  **Routes (Controller Layer)**: `app/routes/`
    *   **Role**: The "Front Desk". It receives HTTP requests, checks if the user is logged in (Auth), parses the JSON data, and calls the Service layer. It *never* talks to the database directly.
2.  **Services (Business Logic Layer)**: `app/services/`
    *   **Role**: The "Brain". It contains the business rules.
    *   *Example*: "Check if we have enough stock before selling." "Calculate total cost."
3.  **Models (Data Layer)**: `app/models/`
    *   **Role**: The "Blueprint". Defines what the data looks like (tables, columns, relationships).
4.  **Database (Persistence Layer)**: `app/database.py`
    *   **Role**: The "Storage". SQLAlchemy manages the actual SQL connections.

---

## 3. Request Lifecycle: "The Journey of a Request"
*Scenario: A user wants to sell 5 Brake Pads.*

### Step 1: The Entry Point (`main.py`)
*   The application starts here. It creates the Flask app and registers the "Blueprints" (groups of routes).

### Step 2: The Route (`app/routes/transaction_routes.py`)
*   **User sends**: `POST /api/transactions` with `{"spare_part_id": 1, "quantity": 5}`.
*   **The Route**:
    1.  Checks the `@token_required` decorator (Is the user logged in?).
    2.  Reads the JSON data.
    3.  Calls `TransactionService.process_transaction(data)`.

### Step 3: The Service (`app/services/transaction_service.py`)
*   **The Service**:
    1.  **Validation**: Queries the database (via Model) to find the part.
    2.  **Business Logic**: Checks `if part.quantity < 5`. If true, it stops and returns an error ("Insufficient stock").
    3.  **Calculation**: Calculates `total_cost = price * 5`.
    4.  **Atomic Update**:
        *   Reduces stock: `part.quantity -= 5`
        *   Creates record: `new_transaction = Transaction(...)`
        *   **Commits**: Calls `db.session.commit()`. This saves *everything* at once. If anything fails, it `rollbacks`.

### Step 4: The Model (`app/models/transaction.py`)
*   SQLAlchemy translates the Python objects into a SQL query:
    *   `UPDATE spare_parts SET quantity = 95 WHERE id = 1;`
    *   `INSERT INTO transactions (...) VALUES (...);`

### Step 5: The Response
*   The Service returns the new transaction object.
*   The Route converts it to JSON (`to_dict()`) and sends back `201 Created`.

---

## 4. Key Technical Decisions (Why did you do X?)

### Q: Why use Services? Why not put logic in Routes?
**A:** "To keep the code clean and testable. If I put logic in routes, I can't reuse it. By using services, I can call `InventoryService.add_part()` from a route, a script, or a test without duplicating code."

### Q: How do you handle concurrency? (Two people buying the last item)
**A:** "I used `SparePart.query.with_for_update()` in the Transaction Service. This locks the database row for that specific part until the transaction is finished, preventing race conditions."

### Q: Why SQLAlchemy?
**A:** "It provides a powerful ORM that protects against SQL Injection and allows me to work with Python objects instead of raw SQL strings, making the code more maintainable."
