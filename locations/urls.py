from django.urls import path

from . import views

urlpatterns = [
    path("", views.location_list, name="location_list"),
    path("manage/", views.manage_locations, name="manage_locations"),
    path("manage/add/", views.location_add, name="location_add"),
    path("manage/<int:pk>/edit/", views.location_edit, name="location_edit"),
]
