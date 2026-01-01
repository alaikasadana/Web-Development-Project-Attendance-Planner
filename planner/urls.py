from django.urls import path

from . import views

app_name = "planner"

urlpatterns = [
    path("", views.home, name="home"),
    path("remove/<int:position>/", views.remove_subject, name="remove"),
]
