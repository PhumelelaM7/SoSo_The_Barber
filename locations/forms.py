from django import forms

from .models import StoreLocation


class StoreLocationForm(forms.ModelForm):
    """Used by the owner to add or edit a store location."""

    class Meta:
        model = StoreLocation
        fields = ["name", "address", "latitude", "longitude", "is_active"]
        widgets = {"address": forms.Textarea(attrs={"rows": 2})}
