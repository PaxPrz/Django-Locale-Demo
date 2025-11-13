from django.db import models
from django_quill.fields import QuillField
from parler.models import TranslatableModel, TranslatedFields

# Create your models here.
class Students(TranslatableModel):
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
        details = QuillField(null=True, blank=True),
    )
    en_name = models.CharField(max_length=100)
    age = models.IntegerField()
    en_details = QuillField(null=True, blank=True)

    def __str__(self):
        return f"Student: {self.name}"
    
 

class School(TranslatableModel):
    translations = TranslatedFields(
        name = models.CharField(max_length=100),
    )
    year = models.IntegerField()

    def __str__(self):
        return f"School: {self.name}"
    