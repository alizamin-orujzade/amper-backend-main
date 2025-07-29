from django.urls import path
from . import views


app_name = "policies_api"


urlpatterns = [
    path("", views.LegalDocumentListView.as_view(), name="legal-document-list"),
    path("<title>", views.LegalDocumentSingleView.as_view(), name="legal-document-single"),
]

