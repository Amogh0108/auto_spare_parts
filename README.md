# Auto Spare Parts Management System

A backend-focused Auto Spare Parts Management System built with Python, Flask, MySQL, and SQLAlchemy.

## Features

- **User Management**: Admin and Store Manager roles with JWT authentication.
- **Inventory Management**: CRUD operations for spare parts, low-stock alerts.
- **Supplier Management**: Manage suppliers and map them to parts.
- **Transactions**: Atomic transactions for selling parts with automatic inventory reduction.

## Tech Stack

- **Language**: Python
- **Framework**: Flask
- **Database**: MySQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT (JSON Web Tokens)

## Setup Instructions

1.  **Clone the repository** (if applicable).
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure Database**:
    - Ensure you have a MySQL server running.
    - Create a database named `spare_parts_db`.
    - Set the `DATABASE_URL` environment variable or update `config.py` with your connection string.
    - Default: `mysql+pymysql://root:password@localhost/spare_parts_db`
4.  **Initialize Database**:
    - Run the application, it will create tables automatically (or use flask shell).
    - *Note: For this demo, tables are created when the app starts if you add `db.create_all()` in `main.py` or run it manually.*
    - To initialize manually:
      ```bash
      python
      >>> from main import app, db
      >>> with app.app_context(): db.create_all()
      ```
5.  **Run the Application**:
    ```bash
    python main.py
    ```

## API Endpoints

### Auth
- `POST /auth/register`: Register a new user.
- `POST /auth/login`: Login and get a token.

### Suppliers
- `GET /api/suppliers`: List all suppliers.
- `POST /api/suppliers`: Add a new supplier.
- `PUT /api/suppliers/<id>`: Update a supplier.

### Inventory
- `GET /api/parts`: List all parts (Query param: `?low_stock=10`).
- `POST /api/parts`: Add a new part.
- `PUT /api/parts/<id>`: Update a part.
- `DELETE /api/parts/<id>`: Delete a part.

### Transactions
- `POST /api/transactions`: Create a transaction (sell part).
- `GET /api/transactions`: View transaction history.
