from django.urls import path

from . import views

app_name = "tides"

urlpatterns = [
    path("", views.TideTableView.as_view(), name="tide_table"),
]
