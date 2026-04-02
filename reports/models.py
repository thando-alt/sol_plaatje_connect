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
    
    # NEW: Fields for map coordinates
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, help_text="Latitude coordinate for map")
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True, help_text="Longitude coordinate for map")
    
    # Optional: For resolved date tracking
    resolved_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.category} - {self.location_description} ({self.status})"
