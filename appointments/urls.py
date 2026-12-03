from django.urls import path

from . import views

urlpatterns = [
    # Customer
    path("book/", views.book_appointment, name="book_appointment"),
    path("mine/", views.my_appointments, name="my_appointments"),
    path("<int:pk>/cancel/", views.cancel_appointment, name="cancel_appointment"),
    # Barber
    path(
        "barber/<int:pk>/<str:action>/",
        views.barber_update_appointment,
        name="barber_update_appointment",
    ),
    path("barber/schedule/", views.barber_schedule, name="barber_schedule"),
    path(
        "barber/schedule/<int:pk>/edit/",
        views.barber_schedule_edit,
        name="barber_schedule_edit",
    ),
    path(
        "barber/schedule/<int:pk>/delete/",
        views.barber_schedule_delete,
        name="barber_schedule_delete",
    ),
    # Owner
    path("all/", views.owner_appointments, name="owner_appointments"),
]
