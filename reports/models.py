from django.db import models

# Create your models here.

class IssueReport(models.Model):
    CATEGORY_CHOICES = [
        ('water', 'Water Leak'),
        ('electricity', 'Electricity Fault'),
        ('pothole', 'Pothole'),
        ('waste', 'Waste Collection'),
        ('other', 'Other'),
    ]
    STATUS_CHOICES = [
        ('submitted', 'Submitted'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ]

    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    location_description = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    photo = models.ImageField(upload_to='issue_photos/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - {self.location_description} ({self.status})"
