from django.shortcuts import render

def dashboard(request):
    return render(request, 'citizen_dashboard.html')