# Blog API

A RESTful Blog API built with Django REST Framework, featuring JWT authentication, post and comment management, and powerful search and filtering capabilities.

## Features

- User registration and login with JWT authentication
- Access and refresh token support
- Create, read, update, and delete blog posts
- Create and read comments on posts
- Users can edit and delete only their own posts
- Users can delete only their own comments
- Public read access for posts and comments
- Search posts by title, content, and author username
- Filter posts by category and author
- Order posts by title and creation date
- Pagination (10 posts per page)
- Category listing
- Swagger API Documentation using drf-spectacular
- Interactive API testing with JWT Authentication
- Interactive API documentation with Swagger UI
## Tech Stack

- Python
- Django
- Django REST Framework
- SimpleJWT
- MySQL
- django-filter

## Project Setup

### 1. Clone the Repository

```bash
git clone https://github.com/khattaksalman/Django-Blog-API.git
cd Django-Blog-API
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Copy `.env.example` and rename the copy to `.env`.

Add your own values:

```env
SECRET_KEY=your_secret_key_here
DEBUG=True

DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password_here
DB_HOST=localhost
DB_PORT=3306
```

To generate a new secret key, run:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 6. Create a MySQL Database

Open MySQL and create your database:

```sql
CREATE DATABASE your_database_name;
```

Make sure the database name matches `DB_NAME` in your `.env` file.

### 7. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register a new user |
| POST | `/api/auth/login/` | Login and obtain JWT tokens |
| POST | `/api/auth/token/refresh/` | Refresh access token |
| GET | `/api/auth/posts/` | Get all posts |
| POST | `/api/auth/posts/` | Create a post (login required) |
| GET | `/api/auth/posts/{id}/` | Get post details |
| PUT/PATCH | `/api/auth/posts/{id}/` | Update own post (owner only) |
| DELETE | `/api/auth/posts/{id}/` | Delete own post (owner only) |
| GET | `/api/auth/posts/{id}/comments/` | Get comments of a post |
| POST | `/api/auth/posts/{id}/comments/` | Add a comment (login required) |
| DELETE | `/api/auth/comments/{id}/` | Delete own comment (owner only) |
| GET | `/api/auth/categories/` | Get all categories |

**Note:** These URLs follow the current project configuration where `core.urls` is included under `/api/auth/`.

## Authentication

Protected endpoints require a JWT access token in the request header:

```
Authorization: Bearer <access_token>
```

## Search, Filter, and Ordering Examples

- Search: `/api/auth/posts/?search=python`
- Filter by category: `/api/auth/posts/?category=1`
- Filter by author: `/api/auth/posts/?author=2`
- Order by newest first: `/api/auth/posts/?ordering=-created_at`
- Pagination: `/api/auth/posts/?page=2`

## API Documentation

Swagger UI:

http://127.0.0.1:8000/api/docs/

OpenAPI Schema:

http://127.0.0.1:8000/api/schema/

Swagger UI:

http://127.0.0.1:8000/api/docs/