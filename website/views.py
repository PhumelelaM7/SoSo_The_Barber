# Import Django's render shortcut for displaying templates.
from django.shortcuts import render


def home(request):
    """Display the public SoSo The Barber home page."""

    # Render the website's home page template.
    return render(
        request,
        "website/home.html",
    )