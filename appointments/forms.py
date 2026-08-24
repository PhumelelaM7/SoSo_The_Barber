from django import forms

from appointments.models import Appointment
from services.models import Service


class AppointmentForm(forms.ModelForm):
    """Form used by customers to request an appointment."""

    class Meta:
        model = Appointment

        # These are the fields the customer is allowed to submit.
        fields = [
            "service",
            "appointment_date",
            "start_time",
            "customer_notes",
        ]

        # Configure how the fields appear in the browser.
        widgets = {
            "appointment_date": forms.DateInput(
                attrs={
                    "type": "date",
                },
            ),
            "start_time": forms.TimeInput(
                attrs={
                    "type": "time",
                },
            ),
            "customer_notes": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Add any notes for the barber.",
                },
            ),
        }

    def __init__(self, *args, **kwargs):
        """Configure the appointment form."""

        super().__init__(*args, **kwargs)

        # Only active services should be available to customers.
        self.fields["service"].queryset = Service.objects.filter(
            is_active=True,
        )