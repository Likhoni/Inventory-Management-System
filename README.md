# Inventory Management System - Django REST Framework

## 1. Setup

Create and activate a virtual environment.

### Windows PowerShell

```powershell
python -m venv myenv
myenv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create migrations:

```powershell
python manage.py makemigrations
python manage.py migrate
```

Create an admin/superuser:

```powershell
python manage.py createsuperuser
```

Run:

```powershell
python manage.py runserver
```

## 2. Important

The project uses a custom user model:

```text
AUTH_USER_MODEL = "inventory.User"
```

The login uses email + password.

## 3. API Endpoints

### Authentication

```text
POST /api/register/
POST /api/login/
POST /api/logout/
GET  /api/profile/
PUT  /api/profile/
PATCH /api/profile/
```

### Customer Categories

```text
GET    /api/customer-categories/
POST   /api/customer-categories/
GET    /api/customer-categories/<id>/
PUT    /api/customer-categories/<id>/
PATCH  /api/customer-categories/<id>/
DELETE /api/customer-categories/<id>/
```

### Customers

```text
GET    /api/customers/
POST   /api/customers/
GET    /api/customers/<id>/
PUT    /api/customers/<id>/
PATCH  /api/customers/<id>/
DELETE /api/customers/<id>/
```

### Products

```text
GET    /api/products/
POST   /api/products/
GET    /api/products/<id>/
PUT    /api/products/<id>/
PATCH  /api/products/<id>/
DELETE /api/products/<id>/
```

Authenticated users can view products. Staff/superusers can modify them.

### Invoices

```text
GET    /api/invoices/
POST   /api/invoices/
GET    /api/invoices/<id>/
PUT    /api/invoices/<id>/
PATCH  /api/invoices/<id>/
DELETE /api/invoices/<id>/
```

Authenticated users can view invoices. Staff/superusers can create/update/delete invoices.

### Invoice Report

```text
GET /api/reports/invoices/
```

Example response:

```json
{
    "total_invoices": 5,
    "total_sales": "12500.00",
    "total_products_sold": 28
}
```

## 4. Example JSON

### Register

```json
{
    "email": "user@example.com",
    "password": "password123",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "01700000000",
    "address": "Dhaka"
}
```

### Customer Category

```json
{
    "name": "Regular Customer",
    "description": "Regular customers"
}
```

### Customer

```json
{
    "name": "ABC Customer",
    "email": "abc@example.com",
    "phone": "01700000000",
    "address": "Dhaka",
    "category": 1
}
```

### Product

```json
{
    "name": "Laptop",
    "sku": "LAP-001",
    "description": "Business laptop",
    "price": "75000.00",
    "stock": 10
}
```

### Invoice

```json
{
    "invoice_number": "INV-001",
    "customer": 1,
    "items": [
        {
            "product": 1,
            "quantity": 2,
            "price": "75000.00"
        }
    ]
}
```

The invoice total is calculated automatically.

## 5. Permission

- Unauthenticated users cannot access protected APIs.
- Authenticated users can view products and invoices.
- Staff/superusers can create, update and delete products.
- Authenticated users can create invoices.
- Staff/superusers can update and delete invoices.

## 6. Admin

Open:

```text
http://127.0.0.1:8000/admin/
```

Use the superuser credentials created with:

```powershell
python manage.py createsuperuser
```
