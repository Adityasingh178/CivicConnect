from django.urls import path
from .views import *

urlpatterns = [
    path('dashboard', dashboard, name='citizen_dashboard'),
]