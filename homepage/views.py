
import re

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction

from .models import signupm


# HOMEPAGE VIEW
def home(request):
    return render(request, 'home.html')


# SIGNUP VIEW
def signup(request):

    if request.method == "POST":

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not username or not email or not password or not confirm_password:
            messages.error(request, "All fields are required!")

        elif len(username) < 3 or not re.fullmatch(r'[A-Za-z0-9_]+', username):
            messages.error(request, "Enter a valid username!")

        else:
            try:
                validate_email(email)
            except ValidationError:
                messages.error(request, "Enter a valid email address!")
                return render(request, 'signup.html')

            if signupm.objects.filter(username__iexact=username).exists():
                messages.error(request, "Username already exists!")

            elif signupm.objects.filter(email__iexact=email).exists():
                messages.error(request, "Email already registered!")

            elif len(password) < 8:
                messages.error(request, "Password must contain at least 8 characters!")

            elif not re.search(r'[A-Za-z]', password) or not re.search(r'\d', password):
                messages.error(request, "Password must contain a letter and a number!")

            elif password != confirm_password:
                messages.error(request, "Passwords do not match!")

            else:
                try:
                    with transaction.atomic():
                        signupm.objects.create(
                            username=username,
                            email=email,
                            password=make_password(password)
                        )

                    messages.success(
                        request,
                        "Account created successfully! Please login."
                    )
                    return redirect('login')

                except IntegrityError:
                    messages.error(request, "Username or email already exists!")

        return render(request, 'signup.html', {
            'username': username,
            'email': email
        })

    return render(request, 'signup.html')


# LOGIN VIEW

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password

from .models import signupm


def login(request):

    if request.method == "POST":

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, "Please enter username and password.")
            return render(request, 'login.html')

        try:
            user = signupm.objects.get(username__iexact=username)

            if check_password(password, user.password):

                request.session.flush()

                request.session['citizen_id'] = user.pk
                request.session['citizen_username'] = user.username

                request.session.save()

                print("LOGIN USER ID:", user.pk)
                print("SESSION ID:", request.session.get('citizen_id'))

                return redirect('home')

            else:
                messages.error(request, "Incorrect password!")

        except signupm.DoesNotExist:
            messages.error(request, "Username not found!")

    return render(request, 'login.html')


# LOGOUT VIEW
def logout(request):

    request.session.flush()

    messages.success(request, "You have been logged out successfully!")

    return redirect('home')

from django.shortcuts import render, redirect
from django.contrib import messages

def dashboard(request):

    if not request.session.get('citizen_id'):
        messages.error(request, "Please login first!")
        return redirect('login')

    return render(request, 'citizen_dashboard.html')