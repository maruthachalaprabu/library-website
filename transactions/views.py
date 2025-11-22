from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from books.models import Book
from .models import Transaction
from rest_framework import viewsets, permissions
from .serializers import TransactionSerializer
from django.utils import timezone

@login_required
def my_borrowed_books(request):
    borrowed_books = Transaction.objects.filter(user=request.user, is_returned=False)
    return render(request, 'transactions/my_borrowed_books.html', {'borrowed_books': borrowed_books})

@login_required
def borrow_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if book.available:
        Transaction.objects.create(user=request.user, book=book)
        book.available = False
        book.save()
    return redirect('book_list')

@login_required
def return_book(request, transaction_id):
    transaction = get_object_or_404(Transaction, pk=transaction_id, user=request.user, is_returned=False)
    transaction.is_returned = True
    transaction.returned_at = timezone.now()
    transaction.book.available = True
    transaction.book.save()
    transaction.save()
    return redirect('my_borrowed_books')

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_superuser:
            return Transaction.objects.all()
        return Transaction.objects.filter(user=self.request.user)

