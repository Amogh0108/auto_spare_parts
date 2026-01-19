# System Reference: Auto Spare Parts Management

## 🗄️ Database Schema

### 1. Users Table (`users`)
Stores system users (Admin, Store Managers).
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | Integer | PK, Auto-inc | Unique User ID |
| `username` | String(64) | Unique, Not Null | Login username |
| `password_hash` | String(256) | Not Null | Hashed password |
| `role` | String(20) | Not Null | 'admin' or 'manager' |

### 2. Suppliers Table (`suppliers`)
Companies that supply spare parts.
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | Integer | PK, Auto-inc | Unique Supplier ID |
| `name` | String(100) | Not Null | Supplier Name |
| `contact_info` | String(200) | Nullable | Email/Phone |
| `address` | String(200) | Nullable | Physical Address |

### 3. Spare Parts Table (`spare_parts`)
Inventory items.
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | Integer | PK, Auto-inc | Unique Part ID |
| `name` | String(100) | Not Null | Part Name |
| `category` | String(50) | Not Null | e.g., Engine, Brake |
| `price` | Float | Not Null | Unit Price |
| `quantity` | Integer | Not Null, Default 0 | Current Stock |
| `supplier_id` | Integer | FK, Not Null | Links to `suppliers.id` |
| `last_updated` | DateTime | Default Now | Timestamp of last change |

### 4. Transactions Table (`transactions`)
Sales history.
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | Integer | PK, Auto-inc | Unique Transaction ID |
| `spare_part_id` | Integer | FK, Not Null | Links to `spare_parts.id` |
| `quantity` | Integer | Not Null | Quantity Sold |
| `total_cost` | Float | Not Null | Calculated (Price * Qty) |
| `date` | DateTime | Default Now | Transaction Timestamp |

---

## 🔌 API Endpoints

**Base URL**: `http://127.0.0.1:5000`
**Authentication**: All `/api/*` routes require header `Authorization: Bearer <TOKEN>`

### 🔐 Authentication (`/auth`)

| Method | Endpoint | Description | Request Body |
| :--- | :--- | :--- | :--- |
| `POST` | `/auth/register` | Register new user | `{"username": "admin", "password": "pw", "role": "admin"}` |
| `POST` | `/auth/login` | Login & get Token | `{"username": "admin", "password": "pw"}` |

### 📦 Inventory (`/api/parts`)

| Method | Endpoint | Description | Request Body / Params |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/parts` | List all parts | Query: `?low_stock=10` (optional) |
| `POST` | `/api/parts` | Add new part | `{"name": "Part A", "category": "Engine", "price": 100, "quantity": 50, "supplier_id": 1}` |
| `PUT` | `/api/parts/<id>` | Update part | `{"quantity": 60, "price": 110}` |
| `DELETE` | `/api/parts/<id>` | Delete part | N/A |

### 🚚 Suppliers (`/api/suppliers`)

| Method | Endpoint | Description | Request Body |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/suppliers` | List all suppliers | N/A |
| `POST` | `/api/suppliers` | Add supplier | `{"name": "Bosch", "contact_info": "...", "address": "..."}` |
| `PUT` | `/api/suppliers/<id>` | Update supplier | `{"name": "New Name"}` |

### 💰 Transactions (`/api/transactions`)

| Method | Endpoint | Description | Request Body |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/transactions` | View sales history | N/A |
| `POST` | `/api/transactions` | Sell item (Reduce Stock) | `{"spare_part_id": 1, "quantity": 5}` |
