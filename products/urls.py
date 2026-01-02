from django.urls import path
from .views import add_category, add_product, list_products, list_categories, update_category,delete_category,get_product,update_product,delete_product

urlpatterns = [
    path('categories/', add_category),
    path('products/', add_product),
    path('products/list/', list_products),
    path('categories/list/', list_categories),
    path('categories/update/<int:id>/', update_category),
    path('categories/delete/<int:id>/', delete_category),
    path('products/<int:id>/', get_product),
    path('products/update/<int:id>/', update_product),
    path('products/delete/<int:id>/', delete_product),



]
