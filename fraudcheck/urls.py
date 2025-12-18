from django.urls import path
from .views import predict_message

urlpatterns = [
    path('', predict_message, name='predict'),
]
