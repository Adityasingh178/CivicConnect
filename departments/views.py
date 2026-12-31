
from django.shortcuts import render
from django.db.models import Q
from .models import Department


def departments(request):

    # Get search input
    search = request.GET.get('q', '').strip()

    # Get active departments
    department_list = Department.objects.filter(
        is_active=True
    )

    # Search departments
    if search:
        department_list = department_list.filter(
            Q(name__icontains=search) |
            Q(category__icontains=search) |
            Q(description__icontains=search) |
            Q(office_address__icontains=search)
        )

    # Count all active departments
    total_departments = Department.objects.filter(
        is_active=True
    ).count()

    context = {
        'department_list': department_list.order_by('name'),
        'total_departments': total_departments,
        'search': search,
    }

    return render(request, 'departments.html', context)
