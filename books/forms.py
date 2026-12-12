from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "price", "stock"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Book title"}),
            "author": forms.TextInput(attrs={"placeholder": "Author name"}),
            "price": forms.NumberInput(attrs={"step": "0.01"}),
            "stock": forms.NumberInput(attrs={"min": "0"}),
        }
