from django.urls import path
from .views import *

urlpatterns = [
    path('complaints/', complaints, name='complaints'),
]