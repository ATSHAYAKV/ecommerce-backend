from django.urls import path
from .views import add_to_cart, view_cart, update_cart, delete_cart

urlpatterns = [
    path('add/', add_to_cart),
    path('view/', view_cart),
    path('update/<int:id>/', update_cart),
    path('delete/<int:id>/', delete_cart),

]
