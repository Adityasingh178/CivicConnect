
from django.db import models


class Department(models.Model):

    CATEGORY_CHOICES = [
        ('Roads & Transport', 'Roads & Transport'),
        ('Water Supply', 'Water Supply'),
        ('Electricity', 'Electricity'),
        ('Sanitation', 'Sanitation'),
        ('Public Works', 'Public Works'),
        ('Public Safety', 'Public Safety'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=150, unique=True)

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()

    email = models.EmailField(blank=True)

    phone = models.CharField(max_length=20, blank=True)

    office_address = models.CharField(max_length=255)

    working_hours = models.CharField(
        max_length=100,
        default='Monday - Friday, 10 AM - 5 PM'
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
