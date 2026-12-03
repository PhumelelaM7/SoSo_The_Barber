from django import forms
from django.utils import timezone

from accounts.models import BarberProfile
from locations.models import StoreLocation
from services.models import Service

from .models import BarberSchedule


class BookingSearchForm(forms.Form):
    """First step of booking: pick location, service, barber and date.

    Submitted with GET so the page can show the free slots for the
    chosen combination without any JavaScript.
    """

    location = forms.ModelChoiceField(
        queryset=StoreLocation.objects.filter(is_active=True),
        empty_label="Choose a location",
    )
    service = forms.ModelChoiceField(
        queryset=Service.objects.filter(is_active=True),
        empty_label="Choose a service",
    )
    barber = forms.ModelChoiceField(
        queryset=BarberProfile.objects.filter(active=True).select_related("user"),
        empty_label="Choose a barber",
    )
    date = forms.DateField(
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["date"].widget.attrs["min"] = timezone.localdate().isoformat()

        # Once a location is picked, only list barbers who work there.
        location_id = self.data.get("location") if self.is_bound else None
        if location_id and str(location_id).isdigit():
            self.fields["barber"].queryset = (
                BarberProfile.objects.filter(
                    active=True,
                    schedules__location_id=location_id,
                    schedules__is_active=True,
                )
                .select_related("user")
                .distinct()
            )

    def clean_date(self):
        booking_date = self.cleaned_data["date"]
        if booking_date < timezone.localdate():
            raise forms.ValidationError("Please choose today or a future date.")
        return booking_date


class BookingConfirmForm(BookingSearchForm):
    """Final step: the chosen slot plus optional notes, sent with POST."""

    start_time = forms.TimeField(widget=forms.HiddenInput)
    customer_notes = forms.CharField(
        required=False,
        widget=forms.Textarea(
            attrs={"rows": 3, "placeholder": "Add any notes for the barber."}
        ),
    )


class BarberScheduleForm(forms.ModelForm):
    """Lets a barber add or edit one of their working days."""

    class Meta:
        model = BarberSchedule
        fields = ["location", "day_of_week", "start_time", "end_time", "is_active"]
        widgets = {
            "start_time": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "end_time": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
        }

    def __init__(self, *args, barber, **kwargs):
        super().__init__(*args, **kwargs)
        self.barber = barber
        self.instance.barber = barber
        self.fields["location"].queryset = StoreLocation.objects.filter(is_active=True)

    def clean(self):
        cleaned = super().clean()
        location = cleaned.get("location")
        day = cleaned.get("day_of_week")
        if location is not None and day is not None:
            clash = BarberSchedule.objects.filter(
                barber=self.barber, location=location, day_of_week=day
            ).exclude(pk=self.instance.pk)
            if clash.exists():
                raise forms.ValidationError(
                    "You already have a schedule for this location on that day."
                )
        return cleaned
