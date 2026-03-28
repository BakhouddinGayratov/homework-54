from django.urls import path
from .views import book_detail, book_list, category_list, category_create, category_update, category_delete, \
    category_detail, delete_book, edit_book, add_book

urlpatterns = [
    path('add/', add_book, name='add_book'),
    path("detail/<int:pk>/", book_detail, name='book_detail'),
    path('book/<int:pk>/edit/', edit_book, name='edit_book'),
    path('book/<int:pk>/delete/', delete_book, name='book_delete'),
    path('', book_list, name='book_list'),
    path('categories/', category_list, name='category_list'),
    path('categories/create/', category_create, name='category_create'),
    path('categories/<int:pk>/edit/', category_update, name='category_update'),
    path('categories/<int:pk>/delete/', category_delete, name='category_delete'),
    path('categories/<int:pk>/',category_detail,name='category_detail')
]
