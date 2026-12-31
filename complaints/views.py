
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.exceptions import ValidationError

from .models import Complaint
from accounts.models import signupm


def complaints(request):

    if request.method == 'POST':

        citizen_id = request.session.get('citizen_id')

        if not citizen_id:
            messages.error(request, 'Please login first.')
            return redirect('login')

        try:
            citizen = signupm.objects.get(id=citizen_id)

        except signupm.DoesNotExist:
            request.session.flush()
            messages.error(request, 'Your session has expired. Please login again.')
            return redirect('login')

        title = request.POST.get('title', '').strip()
        category = request.POST.get('category', '')
        priority = request.POST.get('priority', '')
        location = request.POST.get('location', '').strip()
        description = request.POST.get('description', '').strip()
        image = request.FILES.get('image')

        if not all([title, category, priority, location, description]):
            messages.error(request, 'Please fill all required fields.')
        else:
            try:
                complaint = Complaint(
                    citizen=citizen,
                    title=title,
                    category=category,
                    priority=priority,
                    location=location,
                    description=description,
                    image=image
                )

                complaint.full_clean()
                complaint.save()

                messages.success(request, 'Complaint submitted successfully!')
                return redirect('complaints')

            except ValidationError as e:
                messages.error(request, str(e))

    citizen_id = request.session.get('citizen_id')

    my_complaints = Complaint.objects.none()

    if citizen_id:
        my_complaints = Complaint.objects.filter(
            citizen_id=citizen_id
        ).order_by('-created_at')

    return render(request, 'complaints.html', {
        'my_complaints': my_complaints
    })
