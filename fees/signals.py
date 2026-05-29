from django.db.models.signals import m2m_changed, pre_save
from django.dispatch import receiver
from .models import FeeRequest, HabitantPayment

@receiver(m2m_changed, sender=FeeRequest.target_habitants.through)
def auto_create_habitant_payments(sender, instance, action, pk_set, **kwargs):
    if action == 'post_add':
        payments_to_create = []
        for pk in pk_set:
            # Check if payment already exists for this fee_request and habitant
            if not HabitantPayment.objects.filter(fee_request=instance, habitant_id=pk).exists():
                payments_to_create.append(
                    HabitantPayment(
                        fee_request=instance,
                        habitant_id=pk,
                        amount=instance.amount_per_habitant,
                        status='pending'
                    )
                )
        if payments_to_create:
            HabitantPayment.objects.bulk_create(payments_to_create)

@receiver(pre_save, sender=FeeRequest)
def cascade_status_on_close(sender, instance, **kwargs):
    if instance.id:
        try:
            old_instance = FeeRequest.objects.get(id=instance.id)
            if old_instance.status != 'closed' and instance.status == 'closed':
                HabitantPayment.objects.filter(
                    fee_request=instance,
                    status='pending'
                ).update(status='overdue')
        except FeeRequest.DoesNotExist:
            pass
