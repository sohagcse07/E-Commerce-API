# 🛒 E-Commerce API (Django + DRF + JWT)

This is a backend API for an e-commerce platform built with **Django Rest Framework (DRF)**.  
It supports user authentication with **JWT**, product management, shopping cart system, and future checkout/payment integration.

---

## 🚀 Features
- **User Authentication (JWT)**
  - User signup & login
  - Token-based authentication
- **Products**
  - Admin can add, update, delete products
  - Users can view/search products
- **Shopping Cart**
  - Users can add products to cart
  - Remove products from cart
  - View cart with total price
- **Admin Panel**
  - Manage products, stock, and prices
- **Upcoming**
  - Checkout & payment integration (Stripe)

---

![image](ss/JWT.png)
sample workeflow

## 🛠️ Tech Stack
- **Backend:** Django, Django Rest Framework
- **Authentication:** djangorestframework-simplejwt
- **Database:** SQLite (default), can be switched to PostgreSQL/MySQL
- **Tools:** Postman (API testing), Django Admin

---

## 📂 Project Structure
ecommerce/
│── ecommerce/ # Project settings
│── products/ # Product & Cart app
│── users/ # Authentication app
│── manage.py

------

🔑 API Endpoints
Auth

POST /api/auth/signup/ → Register new user

POST /api/auth/login/ → Login (JWT token)

Products

GET /api/products/ → List products

GET /api/products/<id>/ → Retrieve product

POST /api/products/ → Add product (admin only)

PUT /api/products/<id>/ → Update product (admin only)

DELETE /api/products/<id>/ → Delete product (admin only)

Cart

POST /api/cart/add/ → Add product to cart

DELETE /api/cart/remove/<item_id>/ → Remove from cart

GET /api/cart/ → View cart

----

✅ Example Request (Signup)
POST /api/auth/signup/
Content-Type: application/json

{
  "username": "sohag",
  "password": "mypassword123",
  "email": "sohag@example.com"
}