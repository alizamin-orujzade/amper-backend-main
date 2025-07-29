from rest_framework import generics
from ..models import LegalDocument
from .serializer import LegalDocumentSerializer


class LegalDocumentListView(generics.ListAPIView):
    serializer_class = LegalDocumentSerializer

    def get_queryset(self):
        return LegalDocument.objects.filter(is_active=True)


class LegalDocumentSingleView(generics.RetrieveAPIView):
    serializer_class = LegalDocumentSerializer
    lookup_field = "title"

    def get_queryset(self):
        return LegalDocument.objects.filter(is_active=True)


