from django.db import models
from django.conf import settings
from books.models import Book
from django.utils import timezone

class Transaction(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrowed_at = models.DateTimeField(auto_now_add=True)
    returned_at = models.DateTimeField(blank=True, null=True)
    is_returned = models.BooleanField(default=False)

    def return_book(self):
        self.is_returned = True
        self.returned_at = timezone.now()
        self.book.available = True
        self.book.save()
        self.save()

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"
