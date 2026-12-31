from django.urls import path
from .views import *

urlpatterns = [
    path('departments/', departments, name='departments'),
]