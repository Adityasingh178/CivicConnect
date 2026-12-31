from django.db import models
from accounts.models import signupm


class Complaint(models.Model):

    CATEGORY_CHOICES = [
        ('Roads & Potholes', 'Roads & Potholes'),
        ('Water Supply', 'Water Supply'),
        ('Electricity', 'Electricity'),
        ('Sanitation', 'Sanitation'),
        ('Streetlights', 'Streetlights'),
        ('Public Spaces', 'Public Spaces'),
    ]

    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Urgent', 'Urgent'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    citizen = models.ForeignKey(
        signupm,
        on_delete=models.CASCADE,
        related_name='complaints'
    )

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES
    )

    location = models.CharField(max_length=255)

    description = models.TextField()

    image = models.ImageField(
        upload_to='complaints/',
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title