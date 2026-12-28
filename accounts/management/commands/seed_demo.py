"""Load the SoSo The Barber shop data so the app can be tried end to end.

Creates the two shop branches, the price list, the test login accounts
(with realistic display names) and Monday to Saturday schedules.
Run it on a development database only.

    python manage.py seed_demo
    python manage.py seed_demo --password "choose-a-password"

The password comes from --password, then the DEMO_PASSWORD environment
variable, and otherwise a random one is generated and printed once.
Running the command again is safe: existing records are updated in place.
"""

import io
import os
import secrets
from datetime import time
from decimal import Decimal

from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction

from accounts.models import BarberProfile, CustomerProfile, User
from appointments.models import BarberSchedule
from locations.models import StoreLocation
from services.models import Service, ServiceCategory

SHOP_PHONE = "076 186 5013"

# Both branches confirmed active by the owner.
LANGA = "Langa Junction"
CBD = "Cape Town CBD (Plein Street)"
LOCATIONS = [
    # name, address, latitude, longitude
    # Langa Junction mall pin: Shoprite Langa, Langa Junction (-33.940349, 18.529914).
    (LANGA, "Shop 12, Langa Junction, 12 Sandile Rd, Langa, Cape Town, 7455",
     "-33.940349", "18.529914"),
    # Plein Street, Cape Town City Centre, from OpenStreetMap (-33.926655, 18.420676).
    (CBD, "55 Plein Street, Cape Town City Centre, Cape Town, 8001",
     "-33.926655", "18.420676"),
]

# Old placeholder records removed by this command.
OLD_LOCATION_NAMES = ["Demo Shop"]
OLD_SERVICE_NAMES = ["Classic Haircut", "Beard Grooming", "Hair & Beard"]
OLD_CATEGORY_NAMES = ["Haircuts", "Fades", "Beard services", "Grooming"]

# (category, name, description, price, minutes), in display order.
SERVICES = [
    ("Cuts & Shaves", "Fade", "", "150.00", 30),
    ("Cuts & Shaves", "Scissors Top", "", "180.00", 45),
    ("Cuts & Shaves", "Gents Full Head Scissor", "", "220.00", 45),
    ("Cuts & Shaves", "Buzz Cut", "", "100.00", 20),
    ("Cuts & Shaves", "Head Shave", "", "150.00", 30),
    ("Cuts & Shaves", "Hot Towel Shave", "", "150.00", 30),
    ("Kids & Specials", "Kids under 10yrs", "", "120.00", 30),
    ("Kids & Specials", "Kids under 10yrs Scissor Top", "", "140.00", 30),
    ("Kids & Specials", "Kids under 10yrs Full Scissors", "", "180.00", 45),
    ("Kids & Specials", "Students", "", "150.00", 30),
    ("Kids & Specials", "Pensioners", "", "100.00", 30),
    ("Beard & Grooming", "Beard Shave with Clipper", "", "70.00", 20),
    ("Beard & Grooming", "Beard Clean Up with Clipper", "", "70.00", 20),
    ("Beard & Grooming", "Fiber Line Up (Trim)", "", "70.00", 15),
    ("Beard & Grooming", "Wax Nose & Ears", "", "70.00", 15),
    ("Beard & Grooming", "Threading", "", "80.00", 15),
    ("Beard & Grooming", "Full Color",
     "From R150 to R250 depending on length and style.", "150.00", 45),
    ("Extras", "Medi & Pedi (Combo)", "", "350.00", 60),
    ("Extras", "Medi", "", "150.00", 30),
    ("Extras", "Pedi", "", "250.00", 45),
]

LEAD_BIO = (
    "Founder and lead barber specializing in skin fades, sharp line-ups, "
    "and scissor work."
)

# username, first, last, role, email
USERS = [
    ("demo_owner", "Soso", "M.", User.Role.OWNER, "owner@sosothebarber.co.za"),
    ("demo_barber", "Soso", "M.", User.Role.BARBER, "soso@sosothebarber.co.za"),
    ("siya_barber", "Siya", "Ndlovu", User.Role.BARBER, "siya.ndlovu@sosothebarber.co.za"),
    ("lunga_barber", "Lunga", "Mthembu", User.Role.BARBER, "lunga.mthembu@sosothebarber.co.za"),
    ("demo_customer", "Thabo", "Mokoena", User.Role.CUSTOMER, "thabo.mokoena@example.com"),
]

# barber username, bio, branch
BARBERS = [
    ("demo_barber", LEAD_BIO, LANGA),
    ("siya_barber", "Barber at Langa Junction known for clean fades and beard work.", LANGA),
    ("lunga_barber", "Barber at 55 Plein Street focused on scissor cuts and sharp line-ups.", CBD),
]


class Command(BaseCommand):
    help = "Create the shop branches, price list, test logins, barbers and schedules."

    def add_arguments(self, parser):
        parser.add_argument("--password", help="Password for the test login users.")

    @transaction.atomic
    def handle(self, *args, **options):
        call_command("setup_roles", stdout=io.StringIO())

        password = options["password"] or os.getenv("DEMO_PASSWORD")
        generated = not password
        if generated:
            password = secrets.token_urlsafe(9)

        users = {}
        for username, first, last, role, email in USERS:
            users[username] = self._user(username, first, last, role, email, password)
        owner = users["demo_owner"]
        owner.is_staff = True
        owner.is_superuser = True
        owner.save()

        CustomerProfile.objects.update_or_create(
            user=users["demo_customer"], defaults={"phone_number": "072 415 8920"}
        )

        locations = {}
        for name, address, lat, lng in LOCATIONS:
            locations[name], _ = StoreLocation.objects.update_or_create(
                name=name,
                defaults={
                    "address": address,
                    "latitude": Decimal(lat),
                    "longitude": Decimal(lng),
                    "is_active": True,
                },
            )
        self._remove_old_locations()

        self._remove_old_services()
        for category_name, name, description, price, minutes in SERVICES:
            category, _ = ServiceCategory.objects.get_or_create(name=category_name)
            Service.objects.update_or_create(
                name=name,
                defaults={
                    "category": category,
                    "description": description,
                    "price": Decimal(price),
                    "duration_minutes": minutes,
                    "is_active": True,
                },
            )
        ServiceCategory.objects.filter(
            name__in=OLD_CATEGORY_NAMES, services__isnull=True
        ).delete()

        # Monday to Saturday 08:00 to 18:00. Sunday closed.
        for username, bio, branch in BARBERS:
            barber, _ = BarberProfile.objects.update_or_create(
                user=users[username],
                defaults={"bio": bio, "phone_number": SHOP_PHONE, "active": True},
            )
            location = locations[branch]
            BarberSchedule.objects.filter(barber=barber).exclude(location=location).delete()
            BarberSchedule.objects.filter(
                barber=barber, day_of_week=BarberSchedule.Weekday.SUNDAY
            ).delete()
            for day in range(BarberSchedule.Weekday.MONDAY, BarberSchedule.Weekday.SATURDAY + 1):
                BarberSchedule.objects.update_or_create(
                    barber=barber,
                    location=location,
                    day_of_week=day,
                    defaults={
                        "start_time": time(8, 0),
                        "end_time": time(18, 0),
                        "is_active": True,
                    },
                )

        self.stdout.write(self.style.SUCCESS("Shop data ready."))
        self.stdout.write(
            "Test logins: demo_owner, demo_barber, demo_customer "
            "(plus barbers siya_barber, lunga_barber)"
        )
        if generated:
            self.stdout.write(f"Generated password for all users: {password}")
        else:
            self.stdout.write("Password: the one you supplied.")

    def _remove_old_locations(self):
        for location in StoreLocation.objects.filter(name__in=OLD_LOCATION_NAMES):
            if location.appointments.exists():
                location.barber_schedules.all().delete()
                location.is_active = False
                location.save(update_fields=["is_active", "updated_at"])
            else:
                location.barber_schedules.all().delete()
                location.delete()

    def _remove_old_services(self):
        for service in Service.objects.filter(name__in=OLD_SERVICE_NAMES):
            if service.appointments.exists():
                service.is_active = False
                service.save(update_fields=["is_active", "updated_at"])
            else:
                service.delete()

    def _user(self, username, first, last, role, email, password):
        user, _ = User.objects.get_or_create(username=username)
        user.first_name = first
        user.last_name = last
        user.email = email
        user.role = role
        user.is_active = True
        user.set_password(password)
        user.save()
        return user
