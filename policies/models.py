from django.db import models
from services.mixin import DateMixin
from services.choices import POLICIES_TYPES
from ckeditor.fields import RichTextField




class LegalDocument(DateMixin):
    title = models.CharField(max_length=20, choices=POLICIES_TYPES, unique=True)
    content = RichTextField()
    is_active = models.BooleanField(default=True, verbose_name="Aktivdir?")

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if self.is_active:
            LegalDocument.objects.filter(
                title=self.title,
                is_active=True
            ).exclude(pk=self.pk).update(is_active=False)

        super().save(*args, **kwargs)

