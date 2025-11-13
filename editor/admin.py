from django.contrib import admin
from django_quill.fields import QuillField
from django_quill.widgets import QuillWidget
from .models import Students
from parler.admin import TranslatableAdmin

# Register your models here.
@admin.register(Students)
class StudentsAdmin(TranslatableAdmin):
    list_display = ('en_name', 'age', 'en_details')

    class Media:
        css = {
            'all': ('editor/admin/quill.css',)
        }
