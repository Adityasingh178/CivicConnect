
from django.db import models


class signupm(models.Model):

    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Registered Citizen'
        verbose_name_plural = 'Registered Citizens'
