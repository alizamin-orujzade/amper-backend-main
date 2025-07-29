from django.db import models
from services.uploader import Uploader
from services.generator import CodeGenerator
from services.mixin import DateMixin, AbstractBaseModel
from services.choices import CONNECTOR_TYPES, POWER_SPEEDS, STATUS_CHOICES


class Operator(DateMixin):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to=Uploader.operator_logo_uploader)

    def __str__(self):
        return self.name


class Station(AbstractBaseModel):
    operator = models.ForeignKey(Operator, on_delete=models.CASCADE)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    location_name = models.CharField(max_length=255)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = CodeGenerator.create_slug_shortcode(size=5, model_=self.__class__)
        return super(Station, self).save(*args, **kwargs)


class ChargingPort(AbstractBaseModel):
    station = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='ports')
    connector_type = models.CharField(max_length=20, choices=CONNECTOR_TYPES)
    power_speed = models.CharField(max_length=20, choices=POWER_SPEEDS)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    # count = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.station.operator.name} - {self.connector_type}"



