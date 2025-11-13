from django.db import models
from django_quill.fields import QuillField

# Create your models here.

class Students(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    # details = QuillField(null=True, blank=True)
    details = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Student: {self.name}"
    