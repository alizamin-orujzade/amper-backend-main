from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from ..models import Operator, Station
from .serializer import OperatorSerializer, StationSerializer


class OperatorView(generics.ListCreateAPIView):
    queryset = Operator.objects.all()
    serializer_class = OperatorSerializer
    permission_classes = IsAuthenticatedOrReadOnly,


class StationView(generics.ListCreateAPIView):
    queryset = Station.objects.all()
    serializer_class = StationSerializer


