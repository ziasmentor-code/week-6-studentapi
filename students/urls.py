# students/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentAPIView, StudentDetailAPIView



urlpatterns = [
    path('students/', StudentAPIView.as_view()),  

    path('students/<int:id>/', StudentDetailAPIView.as_view()),
]

