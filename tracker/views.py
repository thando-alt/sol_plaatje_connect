from django.shortcuts import render
from reports.models import IssueReport

def my_reports(request):
    reports = IssueReport.objects.all().order_by('-submitted_at')
    return render(request, 'tracker/my_reports.html', {'reports': reports})