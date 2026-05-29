from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from django.db.models import Sum, Count, Q, F, FloatField
from django.db.models.functions import Cast, Coalesce, NullIf
from django.utils import timezone
from decimal import Decimal
from .models import FeeRequest, HabitantPayment, FinancialReport
from .serializers import FeeRequestSerializer, HabitantPaymentSerializer

class FeeRequestViewSet(viewsets.ModelViewSet):
    serializer_class = FeeRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        qs = FeeRequest.objects.all()
        if not user.is_superuser:
            qs = qs.filter(property=user.property)
        elif 'property' in self.request.query_params:
            qs = qs.filter(property_id=self.request.query_params['property'])

        # Annotate totals and counts
        qs = qs.annotate(
            paid_count=Count('payments', filter=Q(payments__status='paid')),
            pending_count=Count('payments', filter=Q(payments__status='pending')),
            overdue_count=Count('payments', filter=Q(payments__status='overdue')),
            total_expected=Coalesce(Sum('payments__amount'), Decimal('0.0')),
            total_collected=Coalesce(Sum('payments__amount', filter=Q(payments__status='paid')), Decimal('0.0'))
        )

        # Compute collection_rate via annotation
        qs = qs.annotate(
            collection_rate=Coalesce(
                Cast(F('total_collected'), FloatField()) / Cast(NullIf(F('total_expected'), Decimal('0.0')), FloatField()) * 100.0,
                0.0,
                output_field=FloatField()
            )
        )

        return qs

    @action(detail=True, methods=['get'])
    def payments(self, request, pk=None):
        fee_request = self.get_object()
        payments = HabitantPayment.objects.filter(fee_request=fee_request)
        serializer = HabitantPaymentSerializer(payments, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['patch'], url_path='payments/(?P<habitant_id>[^/.]+)')
    def update_payment(self, request, pk=None, habitant_id=None):
        fee_request = self.get_object()
        try:
            payment = HabitantPayment.objects.get(fee_request=fee_request, habitant_id=habitant_id)
        except HabitantPayment.DoesNotExist:
            return Response({'detail': 'Payment not found.'}, status=status.HTTP_404_NOT_FOUND)
        
        new_status = request.data.get('status')
        if new_status and new_status != payment.status:
            payment.status = new_status
            if new_status == 'paid':
                payment.confirmed_by = request.user
                payment.confirmed_at = timezone.now()
                payment.payment_date = timezone.now().date()
            payment.save()
        
        serializer = HabitantPaymentSerializer(payment)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], url_path='send-reminder')
    def send_reminder(self, request, pk=None):
        fee_request = self.get_object()
        payments = HabitantPayment.objects.filter(
            fee_request=fee_request, 
            status__in=['pending', 'overdue']
        )
        count = payments.update(reminder_sent_at=timezone.now())
        return Response({'message': f'Reminders sent to {count} habitants.'})


class MyPaymentsView(ListAPIView):
    serializer_class = HabitantPaymentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return HabitantPayment.objects.filter(habitant=self.request.user)


class MyPaymentsSummaryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        payments = HabitantPayment.objects.filter(habitant=request.user)
        summary = payments.aggregate(
            total_paid_count=Count('id', filter=Q(status='paid')),
            total_paid_amount=Coalesce(Sum('amount', filter=Q(status='paid')), Decimal('0.0')),
            total_pending_count=Count('id', filter=Q(status='pending')),
            total_pending_amount=Coalesce(Sum('amount', filter=Q(status='pending')), Decimal('0.0')),
            total_overdue_count=Count('id', filter=Q(status='overdue')),
            total_overdue_amount=Coalesce(Sum('amount', filter=Q(status='overdue')), Decimal('0.0')),
        )
        return Response({
            'paid': {
                'count': summary['total_paid_count'],
                'amount': summary['total_paid_amount'],
            },
            'pending': {
                'count': summary['total_pending_count'],
                'amount': summary['total_pending_amount'],
            },
            'overdue': {
                'count': summary['total_overdue_count'],
                'amount': summary['total_overdue_amount'],
            }
        })


class FinancialReportView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        if not user.property:
            return Response({'detail': 'User has no associated property.'}, status=status.HTTP_400_BAD_REQUEST)

        month = request.query_params.get('month')
        year = request.query_params.get('year')

        if not month or not year:
            return Response({'detail': 'month and year query parameters are required.'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            month = int(month)
            year = int(year)
        except ValueError:
            return Response({'detail': 'Invalid month or year.'}, status=status.HTTP_400_BAD_REQUEST)

        # Compute property-wide stats for that period
        # Period implies FeeRequests due in that month/year, or created in that month/year. Let's assume due_date month/year.
        qs = HabitantPayment.objects.filter(
            fee_request__property=user.property,
            fee_request__due_date__month=month,
            fee_request__due_date__year=year
        )
        
        aggs = qs.aggregate(
            total_budget_planned=Coalesce(Sum('amount'), Decimal('0.0')),
            total_collected=Coalesce(Sum('amount', filter=Q(status='paid')), Decimal('0.0')),
            units_pending=Count('id', filter=Q(status__in=['pending', 'overdue']))
        )
        
        total_budget_planned = aggs['total_budget_planned']
        total_collected = aggs['total_collected']
        units_pending = aggs['units_pending']
        total_remaining = total_budget_planned - total_collected

        report, created = FinancialReport.objects.update_or_create(
            property=user.property,
            period_month=month,
            period_year=year,
            defaults={
                'total_budget_planned': total_budget_planned,
                'total_collected': total_collected,
                'total_remaining': total_remaining,
                'units_pending': units_pending
            }
        )

        return Response({
            'id': report.id,
            'property': report.property.id,
            'period_month': report.period_month,
            'period_year': report.period_year,
            'total_budget_planned': report.total_budget_planned,
            'total_collected': report.total_collected,
            'total_remaining': report.total_remaining,
            'units_pending': report.units_pending,
            'generated_at': report.generated_at
        })
