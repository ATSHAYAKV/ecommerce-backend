from django.urls import path
from .views import RegisterView, ProfileView, AdminOnlyView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('profile/', ProfileView.as_view()),
    path('admin/', AdminOnlyView.as_view()),
    

]
