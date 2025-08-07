# Inventory Store Manager

A simple Django application for managing a product inventory, built with **Class-Based Views (CBV)** and the **Django REST Framework (DRF)**.

## 🚀 Features

- CRUD operations for **products**, **brands**, and **categories**.
- Retrieve products filtered by **brand** or **category**.

## 🛠 Requirements

- `Python 3.10`
- `pip`
- `virtualenv`
- `MySQL`

## 📦 Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/joelcb23/inventory-store-manager.git
   cd inventory-store-manager
   ```

2. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install all dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Set up environmente variable:
   Configure your `.env` file with valid MySQL credentials and ensure the database `store_inventory_api` exists.

5. Apply migrations:

   ```bash
   python manage.py migrate
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Usage

### 📡 API Endpoints

| Method | Endpoint                              | Description                                           |
| ------ | ------------------------------------- | ----------------------------------------------------- |
| GET    | `/api/store/brands/`                  | Retrieve a list of all brands                         |
| GET    | `/api/store/brands/:id/`              | Retrieve a single brand by ID                         |
| GET    | `/api/store/brands/:id/products/`     | Retrieve products associated with a specific brand    |
| GET    | `/api/store/categories/`              | Retrieve a list of all categories                     |
| GET    | `/api/store/categories/:id/`          | Retrieve a single category by ID                      |
| GET    | `/api/store/categories/:id/products/` | Retrieve products associated with a specific category |
| GET    | `/api/store/products/`                | Retrieve a list of all products                       |

### 📖 API Documentation

For more information, go to `http://localhost:8000/swagger/` to access the all endpoints.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
