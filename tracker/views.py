from django.shortcuts import render
from reports.models import IssueReport

def my_reports(request):
    reports = IssueReport.objects.all().order_by('-submitted_at')
    
    context = {
        'reports': reports,
        'submitted_count': reports.filter(status='submitted').count(),
        'in_progress_count': reports.filter(status='in_progress').count(),
        'resolved_count': reports.filter(status='resolved').count(),
    }
    return render(request, 'tracker/my_reports.html', context)

def community_map(request):
    reports = IssueReport.objects.all().order_by('-submitted_at')
    return render(request, 'tracker/community_map.html', {'reports': reports})