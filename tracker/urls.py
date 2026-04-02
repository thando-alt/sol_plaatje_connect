from django.urls import path
from . import views

urlpatterns = [
    path('my-reports/', views.my_reports, name='my_reports'),
    path('community-map/', views.community_map, name='community_map'),
]
