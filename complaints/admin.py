
from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'citizen',
        'category',
        'priority',
        'status',
        'created_at',
    )

    list_filter = (
        'category',
        'priority',
        'status',
        'created_at',
    )

    search_fields = (
        'title',
        'location',
        'description',
        'citizen__username',
    )

    ordering = ('-created_at',)

    list_editable = ('status',)

    readonly_fields = ('created_at',)
