from decimal import Decimal
from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Book

User = get_user_model()

class BookModelTests(TestCase):
    def test_book_string_representation(self):
        book = Book.objects.create(title="Clean Code", author="Robert Martin", price=Decimal("35.00"), stock=5)
        self.assertEqual(str(book), "Clean Code by Robert Martin")

class BookAPITests(APITestCase):
    def setUp(self):
        self.book = Book.objects.create(title="Clean Code", author="Robert Martin", price=Decimal("35.00"), stock=5)
        self.user = User.objects.create_user(username="intern", password="StrongPass123!")

    def test_public_list(self):
        response = self.client.get("/api/books/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_public_detail(self):
        response = self.client.get(f"/api/books/{self.book.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_anonymous_cannot_create(self):
        response = self.client.post("/api/books/", {"title": "New", "author": "A", "price": "10.00", "stock": 2})
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_can_create(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post("/api/books/", {"title": "New", "author": "A", "price": "10.00", "stock": 2})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_authenticated_can_update(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.put(f"/api/books/{self.book.id}/", {
            "title": "Updated", "author": "Robert Martin", "price": "40.00", "stock": 8
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_authenticated_can_delete(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f"/api/books/{self.book.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_token_endpoint(self):
        response = self.client.post("/api/token/", {"username": "intern", "password": "StrongPass123!"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
