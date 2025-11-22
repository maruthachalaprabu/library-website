from django.contrib import admin
from .models import Transaction

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "book", "borrowed_at", "is_returned", "returned_at")
    search_fields = ("user__username", "book__title")
    list_filter = ("is_returned", "borrowed_at", "returned_at")
    ordering = ("-borrowed_at",)


