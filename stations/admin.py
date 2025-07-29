from django.contrib import admin
from .models import Operator, ChargingPort, Station


admin.site.register(Station)
admin.site.register(Operator)
admin.site.register(ChargingPort)


