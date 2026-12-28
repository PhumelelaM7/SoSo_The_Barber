"""Tests for availability, booking, cancelling and barber actions."""

from datetime import date, time, timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from accounts.models import BarberProfile, CustomerProfile, User
from appointments.models import Appointment, BarberSchedule
from appointments.services import create_booking, get_available_slots
from locations.models import StoreLocation
from services.models import Service, ServiceCategory

PASSWORD = "TestPassword123!"


def next_monday():
    """A Monday strictly in the future, so tests never depend on today."""

    today = timezone.localdate()
    return today + timedelta(days=(7 - today.weekday()) or 7)


class BookingTestData(TestCase):
    """Shared data: one barber working Mondays at one location."""

    def setUp(self):
        self.location = StoreLocation.objects.create(
            name="Main", address="1 Test Road", latitude=0, longitude=0
        )
        self.other_location = StoreLocation.objects.create(
            name="Second", address="2 Test Road", latitude=0, longitude=0
        )
        self.barber_user = User.objects.create_user(
            username="testbarber", password=PASSWORD, role=User.Role.BARBER
        )
        self.barber = BarberProfile.objects.create(user=self.barber_user)
        self.schedule = BarberSchedule.objects.create(
            barber=self.barber,
            location=self.location,
            day_of_week=BarberSchedule.Weekday.MONDAY,
            start_time=time(9, 0),
            end_time=time(18, 0),
        )
        category = ServiceCategory.objects.create(name="Haircuts")
        self.service = Service.objects.create(
            name="Test Haircut", category=category, price=100, duration_minutes=60
        )
        self.customer_user = User.objects.create_user(
            username="testcustomer", password=PASSWORD, role=User.Role.CUSTOMER
        )
        self.customer = CustomerProfile.objects.create(user=self.customer_user)
        self.monday = next_monday()

    def book(self, start=time(9, 0), status=Appointment.Status.APPROVED, **extra):
        values = dict(
            customer=self.customer,
            barber=self.barber,
            location=self.location,
            service=self.service,
            appointment_date=self.monday,
            start_time=start,
            end_time=(
                timezone.datetime.combine(self.monday, start) + timedelta(hours=1)
            ).time(),
            status=status,
        )
        values.update(extra)
        return Appointment.objects.create(**values)


class AvailabilityTests(BookingTestData):
    def test_barber_schedule_is_created(self):
        schedule = BarberSchedule.objects.get(barber=self.barber)
        self.assertEqual(schedule.start_time, time(9, 0))
        self.assertEqual(schedule.end_time, time(18, 0))

    def test_available_slots_require_service_duration(self):
        no_duration = Service(name="Unfinished", price=100, duration_minutes=None)
        with self.assertRaises(ValueError):
            get_available_slots(self.barber, self.location, no_duration, self.monday)

    def test_full_day_has_slots_every_15_minutes(self):
        slots = get_available_slots(self.barber, self.location, self.service, self.monday)
        self.assertEqual(slots[0], time(9, 0))
        # A 60 minute service must end by 18:00, so 17:00 is the last start.
        self.assertEqual(slots[-1], time(17, 0))
        self.assertEqual(len(slots), 33)

    def test_existing_appointment_blocks_slot(self):
        self.book(time(9, 0))
        slots = get_available_slots(self.barber, self.location, self.service, self.monday)
        self.assertNotIn(time(9, 0), slots)
        self.assertNotIn(time(9, 45), slots)
        self.assertIn(time(10, 0), slots)

    def test_cancelled_and_rejected_appointments_free_the_slot(self):
        self.book(time(9, 0), status=Appointment.Status.CANCELLED)
        self.book(time(10, 0), status=Appointment.Status.REJECTED)
        slots = get_available_slots(self.barber, self.location, self.service, self.monday)
        self.assertIn(time(9, 0), slots)
        self.assertIn(time(10, 0), slots)

    def test_booking_at_another_location_blocks_the_barber(self):
        BarberSchedule.objects.create(
            barber=self.barber,
            location=self.other_location,
            day_of_week=BarberSchedule.Weekday.MONDAY,
            start_time=time(9, 0),
            end_time=time(18, 0),
        )
        self.book(time(9, 0), location=self.other_location)
        slots = get_available_slots(self.barber, self.location, self.service, self.monday)
        self.assertNotIn(time(9, 0), slots)

    def test_no_slots_on_days_off_or_wrong_location_or_past(self):
        tuesday = self.monday + timedelta(days=1)
        self.assertEqual(
            get_available_slots(self.barber, self.location, self.service, tuesday), []
        )
        self.assertEqual(
            get_available_slots(
                self.barber, self.other_location, self.service, self.monday
            ),
            [],
        )
        self.assertEqual(
            get_available_slots(
                self.barber, self.location, self.service, self.monday - timedelta(days=14)
            ),
            [],
        )

    def test_create_booking_rejects_taken_slot(self):
        self.book(time(9, 0))
        with self.assertRaises(ValidationError):
            create_booking(
                self.customer, self.barber, self.location, self.service,
                self.monday, time(9, 30),
            )

    def test_create_booking_sets_pending_and_end_time(self):
        appointment = create_booking(
            self.customer, self.barber, self.location, self.service,
            self.monday, time(11, 0), "Short on the sides",
        )
        self.assertEqual(appointment.status, Appointment.Status.PENDING)
        self.assertEqual(appointment.end_time, time(12, 0))


class CustomerBookingFlowTests(BookingTestData):
    def setUp(self):
        super().setUp()
        self.client.login(username="testcustomer", password=PASSWORD)
        self.url = reverse("book_appointment")
        self.choice = {
            "location": self.location.pk,
            "service": self.service.pk,
            "barber": self.barber.pk,
            "date": self.monday.isoformat(),
        }

    def test_search_shows_available_slots(self):
        response = self.client.get(self.url, self.choice)
        self.assertEqual(response.status_code, 200)
        self.assertIn(time(9, 0), response.context["slots"])
        self.assertContains(response, 'value="09:00"')

    def test_posting_a_slot_creates_pending_request(self):
        response = self.client.post(self.url, {**self.choice, "start_time": "10:00"})
        self.assertRedirects(response, reverse("my_appointments"))
        appointment = Appointment.objects.get()
        self.assertEqual(appointment.customer, self.customer)
        self.assertEqual(appointment.status, Appointment.Status.PENDING)
        self.assertEqual(appointment.end_time, time(11, 0))

    def test_posting_a_taken_slot_does_not_double_book(self):
        self.book(time(10, 0))
        response = self.client.post(self.url, {**self.choice, "start_time": "10:30"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Appointment.objects.count(), 1)

    def test_customer_sees_and_cancels_own_appointment(self):
        appointment = self.book(time(9, 0), status=Appointment.Status.PENDING)
        response = self.client.get(reverse("my_appointments"))
        self.assertContains(response, "Test Haircut")
        self.client.post(reverse("cancel_appointment", args=[appointment.pk]))
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.CANCELLED)

    def test_customer_cannot_cancel_someone_elses_appointment(self):
        other_user = User.objects.create_user(
            username="other", password=PASSWORD, role=User.Role.CUSTOMER
        )
        other = CustomerProfile.objects.create(user=other_user)
        appointment = self.book(time(9, 0), customer=other)
        response = self.client.post(reverse("cancel_appointment", args=[appointment.pk]))
        self.assertEqual(response.status_code, 404)

    def test_completed_appointment_cannot_be_cancelled(self):
        appointment = self.book(time(9, 0), status=Appointment.Status.COMPLETED)
        self.client.post(reverse("cancel_appointment", args=[appointment.pk]))
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.COMPLETED)

    def test_barber_cannot_open_booking_page(self):
        self.client.logout()
        self.client.login(username="testbarber", password=PASSWORD)
        self.assertEqual(self.client.get(self.url).status_code, 403)


class BarberActionTests(BookingTestData):
    def setUp(self):
        super().setUp()
        self.client.login(username="testbarber", password=PASSWORD)

    def act(self, appointment, action):
        return self.client.post(
            reverse("barber_update_appointment", args=[appointment.pk, action])
        )

    def test_dashboard_lists_pending_and_upcoming(self):
        self.book(time(9, 0), status=Appointment.Status.PENDING)
        self.book(time(11, 0), status=Appointment.Status.APPROVED)
        response = self.client.get(reverse("barber_dashboard"))
        self.assertEqual(len(response.context["pending"]), 1)
        self.assertEqual(len(response.context["upcoming"]), 1)

    def test_approve_then_complete(self):
        appointment = self.book(time(9, 0), status=Appointment.Status.PENDING)
        self.act(appointment, "approve")
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.APPROVED)
        # Not yet: the appointment is in the future.
        self.act(appointment, "complete")
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.APPROVED)

        # On the day itself the barber can complete it.
        Appointment.objects.filter(pk=appointment.pk).update(
            appointment_date=timezone.localdate()
        )
        self.act(appointment, "complete")
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.COMPLETED)

    def test_reject(self):
        appointment = self.book(time(9, 0), status=Appointment.Status.PENDING)
        self.act(appointment, "reject")
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.REJECTED)

    def test_cannot_complete_a_pending_appointment(self):
        appointment = self.book(time(9, 0), status=Appointment.Status.PENDING)
        self.act(appointment, "complete")
        appointment.refresh_from_db()
        self.assertEqual(appointment.status, Appointment.Status.PENDING)

    def test_cannot_touch_another_barbers_appointment(self):
        other_user = User.objects.create_user(
            username="otherbarber", password=PASSWORD, role=User.Role.BARBER
        )
        other = BarberProfile.objects.create(user=other_user)
        appointment = self.book(
            time(9, 0), status=Appointment.Status.PENDING, barber=other
        )
        self.assertEqual(self.act(appointment, "approve").status_code, 404)

    def test_customer_cannot_approve(self):
        appointment = self.book(time(9, 0), status=Appointment.Status.PENDING)
        self.client.logout()
        self.client.login(username="testcustomer", password=PASSWORD)
        self.assertEqual(self.act(appointment, "approve").status_code, 403)

    def test_barber_manages_own_schedule(self):
        url = reverse("barber_schedule")
        response = self.client.post(
            url,
            {
                "location": self.location.pk,
                "day_of_week": BarberSchedule.Weekday.TUESDAY,
                "start_time": "10:00",
                "end_time": "16:00",
                "is_active": "on",
            },
        )
        self.assertRedirects(response, url)
        tuesday = BarberSchedule.objects.get(day_of_week=BarberSchedule.Weekday.TUESDAY)
        self.assertEqual(tuesday.barber, self.barber)

        # Same location and day twice is refused.
        response = self.client.post(
            url,
            {
                "location": self.location.pk,
                "day_of_week": BarberSchedule.Weekday.TUESDAY,
                "start_time": "09:00",
                "end_time": "12:00",
            },
        )
        self.assertEqual(response.status_code, 200)

        # Hours outside 08:00 to 18:00 are refused.
        response = self.client.post(
            url,
            {
                "location": self.location.pk,
                "day_of_week": BarberSchedule.Weekday.WEDNESDAY,
                "start_time": "07:00",
                "end_time": "12:00",
            },
        )
        self.assertFalse(
            BarberSchedule.objects.filter(
                day_of_week=BarberSchedule.Weekday.WEDNESDAY
            ).exists()
        )

        self.client.post(reverse("barber_schedule_delete", args=[tuesday.pk]))
        self.assertFalse(BarberSchedule.objects.filter(pk=tuesday.pk).exists())


class OwnerAppointmentTests(BookingTestData):
    def test_owner_sees_all_appointments_and_can_filter(self):
        User.objects.create_user(username="owner", password=PASSWORD, role=User.Role.OWNER)
        self.book(time(9, 0), status=Appointment.Status.PENDING)
        self.book(time(11, 0), status=Appointment.Status.COMPLETED)
        self.client.login(username="owner", password=PASSWORD)
        url = reverse("owner_appointments")
        self.assertEqual(len(self.client.get(url).context["appointments"]), 2)
        filtered = self.client.get(url, {"status": "PENDING"}).context["appointments"]
        self.assertEqual(len(filtered), 1)

    def test_customer_cannot_see_all_appointments(self):
        self.client.login(username="testcustomer", password=PASSWORD)
        self.assertEqual(self.client.get(reverse("owner_appointments")).status_code, 403)


class ShopHoursTests(BookingTestData):
    def test_slots_can_start_at_08(self):
        self.schedule.start_time = time(8, 0)
        self.schedule.save()
        slots = get_available_slots(self.barber, self.location, self.service, self.monday)
        self.assertEqual(slots[0], time(8, 0))

    def test_schedule_before_08_is_refused(self):
        schedule = BarberSchedule(
            barber=self.barber,
            location=self.location,
            day_of_week=BarberSchedule.Weekday.TUESDAY,
            start_time=time(7, 30),
            end_time=time(12, 0),
        )
        with self.assertRaises(ValidationError):
            schedule.full_clean()

    def test_sunday_schedule_is_refused(self):
        schedule = BarberSchedule(
            barber=self.barber,
            location=self.location,
            day_of_week=BarberSchedule.Weekday.SUNDAY,
            start_time=time(8, 0),
            end_time=time(18, 0),
        )
        with self.assertRaises(ValidationError):
            schedule.full_clean()

    def test_sunday_has_no_slots_even_with_a_schedule(self):
        BarberSchedule.objects.create(
            barber=self.barber,
            location=self.location,
            day_of_week=BarberSchedule.Weekday.SUNDAY,
            start_time=time(9, 0),
            end_time=time(17, 0),
        )
        sunday = self.monday + timedelta(days=6)
        self.assertEqual(
            get_available_slots(self.barber, self.location, self.service, sunday), []
        )
