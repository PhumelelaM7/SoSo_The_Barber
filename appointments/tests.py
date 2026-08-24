"""Tests"""


from datetime import date, time

from django.test import TestCase

from accounts.models import BarberProfile, User
from appointments.models import Appointment, BarberSchedule
from appointments.services import get_available_slots


class AppointmentAvailabilityTests(TestCase):
    """Test the appointment availability system."""

    def setUp(self):
        """Create the data required for each test."""

        # Create a barber user for the test.
        self.user = User.objects.create_user(
            username="testbarber",
            password="TestPassword123!",
            role=User.Role.BARBER,
        )

        # Create the barber's profile.
        self.barber = BarberProfile.objects.create(
            user=self.user,
        )

        # Create a Monday working schedule.
        BarberSchedule.objects.create(
            barber=self.barber,
            day_of_week=BarberSchedule.Weekday.MONDAY,
            start_time=time(9, 0),
            end_time=time(18, 0),
        )

    def test_barber_schedule_is_created(self):
        """Verify that the barber schedule is stored correctly."""

        schedule = BarberSchedule.objects.get(
            barber=self.barber,
        )

        self.assertEqual(
            schedule.start_time,
            time(9, 0),
        )

        self.assertEqual(
            schedule.end_time,
            time(18, 0),
        )

    def test_available_slots_require_service_duration(self):
        """Verify that services need a duration before booking."""

        from services.models import Service, ServiceCategory

        # Create a category for the test service.
        category = ServiceCategory.objects.create(
            name="Haircuts",
        )

        # Create a service without a duration.
        service = Service.objects.create(
            name="Test Haircut",
            category=category,
            price=100,
            duration_minutes=None,
        )

        # Use a Monday because the test barber works on Monday.
        appointment_date = date(2026, 8, 17)

        with self.assertRaises(Exception):
            get_available_slots(
                self.barber,
                service,
                appointment_date,
            )

    def test_existing_appointment_blocks_slot(self):
        """Verify that an existing appointment blocks its time."""

        from services.models import Service, ServiceCategory

        # Create a service lasting 60 minutes.
        category = ServiceCategory.objects.create(
            name="Haircuts",
        )

        service = Service.objects.create(
            name="Test Haircut",
            category=category,
            price=100,
            duration_minutes=60,
        )

        # Create a customer for the appointment.
        customer_user = User.objects.create_user(
            username="testcustomer",
            password="TestPassword123!",
            role=User.Role.CUSTOMER,
        )

        from accounts.models import CustomerProfile

        customer = CustomerProfile.objects.create(
            user=customer_user,
        )

        # Create an existing appointment from 09:00 to 10:00.
        Appointment.objects.create(
            customer=customer,
            barber=self.barber,
            service=service,
            appointment_date=date(2026, 8, 17),
            start_time=time(9, 0),
            end_time=time(10, 0),
            status=Appointment.Status.APPROVED,
        )

        # Request the available slots.
        available_slots = get_available_slots(
            self.barber,
            service,
            date(2026, 8, 17),
        )

        # 09:00 should no longer be available.
        self.assertNotIn(
            time(9, 0),
            available_slots,
        )

        # 10:00 should still be available.
        self.assertIn(
            time(10, 0),
            available_slots,
        )
