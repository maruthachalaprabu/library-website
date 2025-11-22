from django.urls import path, include
from . import views
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'api/transactions', views.TransactionViewSet)

urlpatterns = [
    path('my-borrowed/', views.my_borrowed_books, name='my_borrowed_books'),
    path('borrow/<int:book_id>/', views.borrow_book, name='borrow_book'),
    path('return/<int:transaction_id>/', views.return_book, name='return_book'),
    path('', include(router.urls)),
]
