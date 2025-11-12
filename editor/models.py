from django.db import models
from django_quill.fields import QuillField
from parler.models import TranslatableModel, TranslatedFields



# Create your models here.

class Students(TranslatableModel):
    translations = TranslatedFields(
        name=models.CharField(max_length=100),
        details=QuillField(null=True, blank=True),
    )
    age = models.IntegerField()

    def __str__(self):
        return f"Student: {self.name}"
    