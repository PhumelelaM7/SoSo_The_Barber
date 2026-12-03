"""Create sample data so the app can be tried end to end.

Everything created here is placeholder demo data, not real business
information. Run it on a development database only.

    python manage.py seed_demo
    python manage.py seed_demo --password "choose-a-password"

The password comes from --password, then the DEMO_PASSWORD environment
variable, and otherwise a random one is generated and printed once.
Running the command again is safe: existing records are reused.
"""

import io
import secrets
from datetime import time
from decimal import Decimal
import os

from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction

from accounts.models import BarberProfile, CustomerProfile, User
from appointments.models import BarberSchedule
from locations.models import StoreLocation
from services.models import Service, ServiceCategory

# (category, name, description, price, minutes)
SERVICES = [
    ("Haircuts", "Classic Haircut",
     "A clean, timeless haircut tailored to your preferred style.", "250.00", 45),
    ("Fades", "Fade",
     "Precision fades with smooth transitions and sharp finishing.", "250.00", 45),
    ("Beard services", "Beard Grooming",
     "Professional beard shaping, trimming and finishing.", "150.00", 30),
    ("Grooming", "Hair & Beard",
     "Complete grooming for a clean, finished look.", "350.00", 60),
]


class Command(BaseCommand):
    help = "Create demo owner, barber, customer, services, a location and schedules."

    def add_arguments(self, parser):
        parser.add_argument("--password", help="Password for the three demo users.")

    @transaction.atomic
    def handle(self, *args, **options):
        call_command("setup_roles", stdout=io.StringIO())

        password = options["password"] or os.getenv("DEMO_PASSWORD")
        generated = not password
        if generated:
            password = secrets.token_urlsafe(9)

        owner = self._user("demo_owner", "Demo", "Owner", User.Role.OWNER, password)
        owner.is_staff = True
        owner.is_superuser = True
        owner.save()

        barber_user = self._user("demo_barber", "Demo", "Barber", User.Role.BARBER, password)
        barber, _ = BarberProfile.objects.get_or_create(
            user=barber_user, defaults={"bio": "Demo barber account."}
        )

        customer_user = self._user(
            "demo_customer", "Demo", "Customer", User.Role.CUSTOMER, password
        )
        CustomerProfile.objects.get_or_create(
            user=customer_user, defaults={"phone_number": "000 000 0000"}
        )

        location, _ = StoreLocation.objects.get_or_create(
            name="Demo Shop",
            defaults={
                "address": "Sample address, edit me in the owner pages",
                "latitude": Decimal("0"),
                "longitude": Decimal("0"),
            },
        )

        for category_name, name, description, price, minutes in SERVICES:
            category, _ = ServiceCategory.objects.get_or_create(name=category_name)
            Service.objects.get_or_create(
                name=name,
                defaults={
                    "category": category,
                    "description": description,
                    "price": Decimal(price),
                    "duration_minutes": minutes,
                },
            )

        # Monday to Friday 09:00 to 17:00, Saturday 09:00 to 14:00.
        hours = {day: (time(9), time(17)) for day in range(5)}
        hours[BarberSchedule.Weekday.SATURDAY] = (time(9), time(14))
        for day, (start, end) in hours.items():
            BarberSchedule.objects.get_or_create(
                barber=barber,
                location=location,
                day_of_week=day,
                defaults={"start_time": start, "end_time": end},
            )

        self.stdout.write(self.style.SUCCESS("Demo data ready."))
        self.stdout.write("Users: demo_owner, demo_barber, demo_customer")
        if generated:
            self.stdout.write(f"Generated password for all three: {password}")
        else:
            self.stdout.write("Password: the one you supplied.")

    def _user(self, username, first, last, role, password):
        user, _ = User.objects.get_or_create(
            username=username,
            defaults={
                "first_name": first,
                "last_name": last,
                "email": f"{username}@example.com",
                "role": role,
            },
        )
        user.role = role
        user.is_active = True
        user.set_password(password)
        user.save()
        return user
