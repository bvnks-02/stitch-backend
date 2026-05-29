from django.core.management.base import BaseCommand
from users.models import CustomUser
from properties.models import Property
from fees.models import FeeCategory, FeeRequest
from messaging.models import Announcement
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help = 'Seeds the database with initial data for testing'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')

        # Check if already seeded
        if CustomUser.objects.filter(email='admin@stitch.dz').exists():
            self.stdout.write(self.style.WARNING('Database seems to be already seeded. Skipping.'))
            return

        # 1. Superuser
        superuser = CustomUser.objects.create_superuser(
            email='admin@stitch.dz',
            full_name='Super Administrator',
            password='password123',
            phone_number='0555000000',
        )
        self.stdout.write(self.style.SUCCESS(f'Created superuser: {superuser.email}'))

        # 2. Properties
        prop1 = Property.objects.create(
            name='Résidence El Mordjane',
            address='Rue des Frères, Zeralda',
            city='Zeralda',
            wilaya='Alger',
            total_units=100
        )
        prop2 = Property.objects.create(
            name='Résidence Les Pins',
            address='Avenue de la Mer, Boumerdes',
            city='Boumerdes',
            wilaya='Boumerdes',
            total_units=50
        )
        self.stdout.write(self.style.SUCCESS('Created properties'))

        # 3. Admins
        admin1 = CustomUser.objects.create_user(
            email='admin.mordjane@stitch.dz',
            full_name='Admin El Mordjane',
            password='password123',
            role='admin_salaried',
            property=prop1,
            created_by=superuser
        )
        admin2 = CustomUser.objects.create_user(
            email='admin.lespins@stitch.dz',
            full_name='Admin Les Pins',
            password='password123',
            role='admin_volunteer',
            property=prop2,
            created_by=superuser
        )
        self.stdout.write(self.style.SUCCESS('Created admins'))

        # 4. Habitants
        habitants_prop1 = []
        for i in range(1, 6):
            h = CustomUser.objects.create_user(
                email=f'habitant{i}.mordjane@stitch.dz',
                full_name=f'Habitant {i} Mordjane',
                password='password123',
                role='habitant',
                property=prop1,
                apartment_number=f'{i}A',
                building_block='A',
                floor_number=i,
                created_by=admin1
            )
            habitants_prop1.append(h)

        habitants_prop2 = []
        for i in range(1, 6):
            h = CustomUser.objects.create_user(
                email=f'habitant{i}.lespins@stitch.dz',
                full_name=f'Habitant {i} Les Pins',
                password='password123',
                role='habitant',
                property=prop2,
                apartment_number=f'{i}B',
                building_block='B',
                floor_number=i,
                created_by=admin2
            )
            habitants_prop2.append(h)
        self.stdout.write(self.style.SUCCESS('Created habitants'))

        # 5. Fee Categories
        cat_maintenance = FeeCategory.objects.create(name='Maintenance', icon_name='build')
        cat_cleaning = FeeCategory.objects.create(name='Cleaning', icon_name='cleaning_services')
        cat_security = FeeCategory.objects.create(name='Security', icon_name='security')
        self.stdout.write(self.style.SUCCESS('Created fee categories'))

        # 6. Fee Requests
        fr1 = FeeRequest.objects.create(
            property=prop1,
            created_by=admin1,
            category=cat_maintenance,
            title='Ascenseur Maintenance Q1',
            description='Maintenance of block A elevator',
            amount_per_habitant=2500.00,
            status='active',
            due_date=timezone.now().date() + timedelta(days=30)
        )
        fr1.target_habitants.set(habitants_prop1) # Signal will create HabitantPayment

        fr2 = FeeRequest.objects.create(
            property=prop1,
            created_by=admin1,
            category=cat_cleaning,
            title='Monthly Cleaning - May',
            description='Standard monthly cleaning fees',
            amount_per_habitant=1000.00,
            status='active',
            due_date=timezone.now().date() + timedelta(days=15)
        )
        fr2.target_habitants.set(habitants_prop1)

        fr3 = FeeRequest.objects.create(
            property=prop2,
            created_by=admin2,
            category=cat_security,
            title='Security Upgrade',
            description='Installing new cameras',
            amount_per_habitant=5000.00,
            status='active',
            due_date=timezone.now().date() + timedelta(days=60)
        )
        fr3.target_habitants.set(habitants_prop2)
        self.stdout.write(self.style.SUCCESS('Created fee requests (and payments via signals)'))

        # 7. Announcements
        Announcement.objects.create(
            property=prop1,
            author=admin1,
            title='Welcome to Stitch!',
            content='This is our new management system.',
            is_pinned=True
        )
        Announcement.objects.create(
            property=prop2,
            author=admin2,
            title='Parking Rules Update',
            content='Please refer to the new parking guidelines.',
            is_pinned=True
        )
        self.stdout.write(self.style.SUCCESS('Created announcements'))

        self.stdout.write(self.style.SUCCESS('Database successfully seeded!'))
