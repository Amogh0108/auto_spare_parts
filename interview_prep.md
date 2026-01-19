# Interview Prep Guide: Auto Spare Parts Management System

## 1. Problem Solved
This system solves the problem of manual inventory tracking and sales management for auto spare parts. It automates stock reduction, tracks sales history, and manages supplier relationships, preventing stockouts and ensuring data accuracy.

## 2. Why MySQL?
MySQL was chosen because:
- **Relational Data**: The data (Parts, Suppliers, Transactions) is highly structured and relational.
- **ACID Compliance**: Critical for financial transactions and inventory management to ensure data integrity.
- **Industry Standard**: Widely used in enterprise backend systems.

## 3. CRUD Implementation
CRUD is implemented using **SQLAlchemy ORM**:
- **Create**: `db.session.add(model)`, `db.session.commit()`
- **Read**: `Model.query.get(id)`, `Model.query.filter_by(...)`
- **Update**: Fetch object, modify attributes, `db.session.commit()`
- **Delete**: `db.session.delete(model)`, `db.session.commit()`

## 4. Data Integrity
- **Foreign Keys**: Enforced at the database level (e.g., `spare_part_id` in Transactions links to `id` in SpareParts).
- **Atomic Transactions**: Used in the Transaction Service. If an error occurs during a sale (e.g., insufficient stock), `db.session.rollback()` is called to revert all changes, ensuring the database never reaches an inconsistent state.
- **Validations**: Input validation in the API layer and constraints in the Database layer (e.g., `nullable=False`).

## 5. Enterprise Alignment
- **Layered Architecture**: Separation of concerns (Routes -> Services -> Models) makes the code maintainable and testable.
- **REST API**: Standard interface for frontend or third-party integration.
- **Scalability**: Stateless authentication (JWT) allows horizontal scaling.
