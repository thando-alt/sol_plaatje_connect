from django.shortcuts import render, redirect
from .models import IssueReport

# Create your views here.

def home(request):
    return render(request, 'reports/home.html')

def report_issue(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        location = request.POST.get('location_description')
        description = request.POST.get('description')
        photo = request.FILES.get('photo')

        IssueReport.objects.create(
            category=category,
            location_description=location,
            description=description,
            photo=photo,
        )
        return redirect('my_reports')

    return render(request, 'reports/report_form.html')
