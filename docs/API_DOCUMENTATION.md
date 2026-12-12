# API Quick Reference

Base URL: `http://127.0.0.1:8000`

## Authentication
`POST /api/token/` with JSON `{"username":"your_user","password":"your_password"}`.

Use returned access token as `Authorization: Bearer <access>` for POST, PUT, PATCH, and DELETE.

## Books
- `GET /api/books/` — list books
- `POST /api/books/` — create book (authenticated)
- `GET /api/books/{id}/` — retrieve book
- `PUT /api/books/{id}/` — replace book (authenticated)
- `PATCH /api/books/{id}/` — update selected fields (authenticated)
- `DELETE /api/books/{id}/` — delete book (authenticated)

## Documentation
- OpenAPI schema: `/api/schema/`
- Swagger UI: `/api/docs/`
- ReDoc: `/api/redoc/`
