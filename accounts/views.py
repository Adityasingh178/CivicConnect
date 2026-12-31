
from django.shortcuts import render
from .models import signupm


def accounts(request):

    # Get logged-in citizen ID from session
    citizen_id = request.session.get('citizen_id')

    citizen = None

    if citizen_id:
        citizen = signupm.objects.filter(id=citizen_id).first()

        # If citizen does not exist, clear invalid session
        if citizen is None:
            request.session.flush()

    return render(request, 'accounts.html', {
        'citizen': citizen
    })
