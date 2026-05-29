import uuid
from django.db import models
from django.conf import settings
from properties.models import Property

class ServiceCategory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    icon_name = models.CharField(max_length=100)

class ServiceProvider(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    specialty = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE, related_name='providers')
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    review_count = models.IntegerField(default=0)
    is_verified = models.BooleanField(default=False)
    contact_phone = models.CharField(max_length=20)
    contact_email = models.EmailField(blank=True, null=True)

class ServiceRequest(models.Model):
    STATUS_CHOICES = (
        ('pending_quotes', 'Pending Quotes'),
        ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    habitant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='service_requests')
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='service_requests')
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE, related_name='service_requests')
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending_quotes')
    scheduled_datetime = models.DateTimeField(null=True, blank=True)
    assigned_provider = models.ForeignKey(ServiceProvider, on_delete=models.SET_NULL, null=True, blank=True, related_name='service_requests')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
