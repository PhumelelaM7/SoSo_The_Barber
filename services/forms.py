from django import forms

from .models import Service


class ServiceForm(forms.ModelForm):
    """Used by the owner to add or edit a service (FR-58)."""

    class Meta:
        model = Service
        fields = [
            "name",
            "category",
            "description",
            "price",
            "duration_minutes",
            "image",
            "is_active",
        ]
        widgets = {"description": forms.Textarea(attrs={"rows": 3})}
