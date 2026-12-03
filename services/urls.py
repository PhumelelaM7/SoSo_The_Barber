from django.urls import path

from . import views

urlpatterns = [
    path("", views.service_list, name="service_list"),
    path("manage/", views.manage_services, name="manage_services"),
    path("manage/add/", views.service_add, name="service_add"),
    path("manage/<int:pk>/edit/", views.service_edit, name="service_edit"),
]
