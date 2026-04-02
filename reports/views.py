from django.shortcuts import render, redirect
from .models import IssueReport

# Create your views here.

def home(request):
    return render(request, 'reports/home.html')

def report_issue(request):
    if request.method == 'POST':
        # Get form data
        category = request.POST.get('category')
        location = request.POST.get('location_description')
        description = request.POST.get('description')
        photo = request.FILES.get('photo')
        
        # Get latitude and longitude (might be empty strings)
        lat = request.POST.get('latitude')
        lng = request.POST.get('longitude')
        
        # Create the report with all fields
        report = IssueReport.objects.create(
            category=category,
            location_description=location,
            description=description,
            photo=photo,
            latitude=float(lat) if lat and lat.strip() else None,
            longitude=float(lng) if lng and lng.strip() else None,
        )
        
        # Redirect to success page with reference number
        return render(request, 'reports/success.html', {'reference_number': report.id})

    return render(request, 'reports/report_form.html')
