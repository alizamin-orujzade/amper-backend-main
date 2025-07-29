from django.db import connections
from django.db.utils import OperationalError


class FailoverRouter:
    def db_for_read(self, model, **hints):
        # Əsas DB işləyirsə onu istifadə et
        try:
            connections['default'].ensure_connection()
            return 'default'
        except OperationalError:
            return 'replica'

    def db_for_write(self, model, **hints):
        return 'default'  # Yazma yalnız əsas DB-yə olur

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        return db == 'default'
