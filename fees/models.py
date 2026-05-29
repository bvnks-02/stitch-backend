import uuid
from django.db import models
from django.conf import settings
from properties.models import Property

class FeeCategory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    icon_name = models.CharField(max_length=100)

class FeeRequest(models.Model):
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('closed', 'Closed'),
        ('archived', 'Archived'),
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='fee_requests')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='created_fee_requests')
    category = models.ForeignKey(FeeCategory, on_delete=models.CASCADE, related_name='fee_requests')
    title = models.CharField(max_length=255)
    description = models.TextField()
    amount_per_habitant = models.DecimalField(max_digits=12, decimal_places=2)
    target_habitants = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='targeted_fee_requests')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    due_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class HabitantPayment(models.Model):
    STATUS_CHOICES = (
        ('paid', 'Paid'),
        ('pending', 'Pending'),
        ('overdue', 'Overdue'),
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    fee_request = models.ForeignKey(FeeRequest, on_delete=models.CASCADE, related_name='payments')
    habitant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='fee_payments')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_date = models.DateField(null=True, blank=True)
    confirmed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='confirmed_payments')
    confirmed_at = models.DateTimeField(null=True, blank=True)
    reminder_sent_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('fee_request', 'habitant')

class FinancialReport(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='financial_reports')
    period_month = models.IntegerField()
    period_year = models.IntegerField()
    total_budget_planned = models.DecimalField(max_digits=12, decimal_places=2)
    total_collected = models.DecimalField(max_digits=12, decimal_places=2)
    total_remaining = models.DecimalField(max_digits=12, decimal_places=2)
    units_pending = models.IntegerField()
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('property', 'period_month', 'period_year')
