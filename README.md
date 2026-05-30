# 🛠️ Django REST API
                       
#  Title:- Build-Mart
This is a simple REST API built using **Django** and **Django REST Framework (DRF)** for managing construction materials, users, wishlists, and shopping carts.

---

## 🚀 How to Run the Project
Follow these simple steps to start the API on your local system:

### Open the project folder in terminal:
```
    Data_APi"
```

### Activate the virtual environment:
```
   cd myenv
   Scripts\activate
   cd data_api
```

### Install required packages:
```
    pip install django djangorestframework pillow
```

### Run database migrations:
```
    python manage.py makemigrations
    python manage.py migrate
```

### Start the server:
```
    python manage.py runserver
```

Now open **`http://127.0.0.1:8000/api/`** in your browser to view the API!

---

## 🔌 API Endpoints

Here is the list of all available API URLs:

| Model Name | Endpoint URL | Description |
| **Register** | `/api/Register/` | View all users or create a new user account. |
| **Register Detail** | `/api/Register/<id>/` | View, update, or delete a specific user. |
| **Login** | `/api/Login/` | View login logs or create a login entry. |
| **Login Detail** | `/api/Login/<id>/` | View, update, or delete a specific login entry. |
| **Product** | `/api/Product/` | View all products or add a new product. |
| **Product Detail** | `/api/Product/<id>/` | View, update, or delete a specific product. |
| **Wishlist** | `/api/Wishlist/` | View all wishlist items or add an item to the wishlist. |
| **Wishlist Detail** | `/api/Wishlist/<id>/` | View or remove an item from the wishlist. |
| **Cart** | `/api/Cart/` | View shopping cart items or add an item to the cart. |
| **Cart Detail** | `/api/Cart/<id>/` | View, update, or remove an item from the cart. |

---

## 📁 Key Files to Check

* **Database Schema:** [models.py] (Defines fields for Register, Product, etc.)
* **Serializers: ** [serializers.py] (Created a Serializers for "Object convert to Jsaon data")
* **URL Paths:** [urls.py] (Defines endpoint routes)
* **API Logic:** [views.py] (Defines List, Create, Update, Delete views)