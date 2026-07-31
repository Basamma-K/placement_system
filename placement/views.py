from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages

from .models import Job, Application


# Home Page
def home(request):
    return render(request, 'home.html')


# Dashboard Page
def dashboard(request):
    return render(request, 'dashboard.html')


# Success Page
def success(request):
    return render(request, 'success.html')


# Jobs Page with Search
def jobs(request):

    search = request.GET.get('search')

    if search:
        jobs = Job.objects.filter(
            company__icontains=search
        )
    else:
        jobs = Job.objects.all()

    return render(
        request,
        'jobs.html',
        {'jobs': jobs}
    )

# Job Details
def job_details(request, id):

    job = get_object_or_404(Job, id=id)

    return render(
        request,
        'job_details.html',
        {'job': job}
    )


# Apply Job
def apply_job(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    if request.method == "POST":

        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        cgpa = request.POST.get('cgpa')
        skills = request.POST.get('skills')


        Application.objects.create(
            job=job,
            fullname=fullname,
            email=email,
            cgpa=cgpa,
            skills=skills
        )


        return redirect('success')


    return render(
        request,
        'apply.html',
        {'job': job}
    )


# Login
def login_view(request):

    if request.method == "POST":

        usn = request.POST.get('usn')
        password = request.POST.get('password')

        user = authenticate(
            username=usn,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('jobs')

        else:

            messages.error(
                request,
                "Invalid USN or Password"
            )

            return redirect('login')

    return render(
        request,
        'login.html'
    )


# Register
def register_view(request):

    if request.method == "POST":

        fullname = request.POST.get('fullname')
        usn = request.POST.get('usn')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')


        if password != confirm_password:

            messages.error(
                request,
                "Passwords do not match"
            )

            return redirect('register')


        if User.objects.filter(username=usn).exists():

            messages.error(
                request,
                "USN already registered"
            )

            return redirect('register')


        User.objects.create_user(
            username=usn,
            email=email,
            password=password,
            first_name=fullname
        )


        messages.success(
            request,
            "Registration Successful"
        )

        return redirect('login')


    return render(
        request,
        'register.html'
    )