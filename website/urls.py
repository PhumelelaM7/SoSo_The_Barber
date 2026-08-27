# Import Django's path function for defining URL routes.
from django.urls import path

# Import the website views.
from . import views


urlpatterns = [
    # Display the public home page at the root URL.
    path(
        "",
        views.home,
        name="home",
    ),
]