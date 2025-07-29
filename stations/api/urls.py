from django.urls import path
from . import views


app_name = "stations_api"


urlpatterns = [
    path("operators/", views.OperatorView.as_view(), name="operators"),
    path("stations/", views.StationView.as_view(), name="stations"),
]

