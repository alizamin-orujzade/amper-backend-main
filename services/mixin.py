from django.db import models


class DateMixin(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SlugMixin(DateMixin):
    slug = models.SlugField(unique=True, editable=False)
    code = models.SlugField(unique=True, editable=False)

    class Meta:
        abstract = True


class AbstractBaseModel(DateMixin):
    code = models.CharField(max_length=10, unique=True, editable=False)

    class Meta:
        abstract = True

