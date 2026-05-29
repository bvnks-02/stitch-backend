from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    FeeRequestViewSet,
    MyPaymentsView,
    MyPaymentsSummaryView,
    FinancialReportView
)

router = DefaultRouter()
router.register(r'requests', FeeRequestViewSet, basename='feerequest')

urlpatterns = [
    path('my-payments/', MyPaymentsView.as_view(), name='my-payments'),
    path('my-payments/summary/', MyPaymentsSummaryView.as_view(), name='my-payments-summary'),
    path('reports/financial/', FinancialReportView.as_view(), name='financial-report'),
    path('', include(router.urls)),
]
