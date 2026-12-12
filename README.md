# Bookstore REST API — Jamwah Studios Week 3

A Django project demonstrating authentication, permissions, generic class-based views, Django REST Framework, JWT authentication, PostgreSQL configuration, Postman testing, and Swagger documentation.

## Features
- Signup, login, logout, and authenticated dashboard.
- Public book browsing.
- Generic ListView, DetailView, CreateView, UpdateView, DeleteView.
- Book model: title, author, price, stock, created_at, updated_at.
- DRF ModelSerializer and ModelViewSet with router-generated CRUD endpoints.
- Public reads and authenticated writes.
- JWT obtain, refresh, and verify endpoints.
- Swagger and ReDoc API documentation.
- Automated model and API tests.
- Importable Postman collection.

## Windows PowerShell setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py makemigrations books
python manage.py migrate
python manage.py createsuperuser
python manage.py test
python manage.py runserver
```

If PowerShell blocks activation, run this in the same terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Database
The project defaults to SQLite for immediate local startup. To use PostgreSQL, install and start PostgreSQL, create a database named `bookstore`, edit `.env`, and set:

```env
DB_ENGINE=postgres
DB_NAME=bookstore
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=127.0.0.1
DB_PORT=5432
```

Then run `python manage.py migrate` again. Never commit `.env`.

## URLs
- Website: http://127.0.0.1:8000/
- Signup: http://127.0.0.1:8000/signup/
- Login: http://127.0.0.1:8000/accounts/login/
- Dashboard: http://127.0.0.1:8000/dashboard/
- Books: http://127.0.0.1:8000/books/
- Admin: http://127.0.0.1:8000/admin/
- API list/create: http://127.0.0.1:8000/api/books/
- API schema: http://127.0.0.1:8000/api/schema/
- Swagger: http://127.0.0.1:8000/api/docs/
- ReDoc: http://127.0.0.1:8000/api/redoc/

## API endpoints

| Method | Endpoint | Access |
|---|---|---|
| GET | `/api/books/` | Public |
| POST | `/api/books/` | JWT authenticated |
| GET | `/api/books/{id}/` | Public |
| PUT/PATCH | `/api/books/{id}/` | JWT authenticated |
| DELETE | `/api/books/{id}/` | JWT authenticated |
| POST | `/api/token/` | Valid username/password |
| POST | `/api/token/refresh/` | Refresh token |
| POST | `/api/token/verify/` | Token verification |

## JWT usage
1. POST to `/api/token/` with `username` and `password`.
2. Copy the `access` token from the response.
3. For write requests, add header: `Authorization: Bearer YOUR_ACCESS_TOKEN`.
4. Use `/api/token/refresh/` with the refresh token when the access token expires.

## Postman
Import `postman/bookstore_collection.json`. Set `base_url` to `http://127.0.0.1:8000`. The token request saves the access token to the collection variable.

## Tests
Run:
```powershell
python manage.py test
```

## GitHub
```powershell
git init
git add .
git commit -m "Complete Django Week 3 Bookstore REST API"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

## Concepts demonstrated
- Authentication verifies identity; authorization controls access.
- Generic CBVs reduce repeated view code.
- Serializers translate model instances and validate incoming API data.
- ModelViewSet supplies standard CRUD actions.
- Routers map ViewSet actions to HTTP endpoints.
- JWT uses signed access and refresh tokens for API authentication.
- PostgreSQL is supported through environment-based settings.
