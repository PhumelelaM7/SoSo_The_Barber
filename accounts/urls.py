# Import Django's built-in authentication views.
from django.contrib.auth import views as auth_views

# Import Django's URL path helper.
from django.urls import path

# Import the views from the accounts application.
from . import views


urlpatterns = [
    # Customer registration.
    path(
        "register/",
        views.register_customer,
        name="register",
    ),

    # User login.
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html",
        ),
        name="login",
    ),

    # User logout.
    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout",
    ),

    # Role-based dashboard entry point.
    # This determines which dashboard the authenticated user should see.
    path(
        "dashboard/",
        views.dashboard,
        name="dashboard",
    ),

    # Customer dashboard.
    path(
        "customer/dashboard/",
        views.customer_dashboard,
        name="customer_dashboard",
    ),

    # Barber dashboard.
    path(
        "barber/dashboard/",
        views.barber_dashboard,
        name="barber_dashboard",
    ),

    # Owner dashboard.
    path(
        "owner/dashboard/",
        views.owner_dashboard,
        name="owner_dashboard",
    ),

    # Customer profile.
    path(
        "customer/profile/",
        views.customer_profile,
        name="customer_profile",
    ),

    # Owner management pages.
    path("owner/barbers/", views.owner_barbers, name="owner_barbers"),
    path("owner/barbers/add/", views.owner_barber_add, name="owner_barber_add"),
    path(
        "owner/barbers/<int:pk>/edit/",
        views.owner_barber_edit,
        name="owner_barber_edit",
    ),
    path("owner/customers/", views.owner_customers, name="owner_customers"),
]
