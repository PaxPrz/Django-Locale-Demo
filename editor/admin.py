from django.contrib import admin
from django_quill.fields import QuillField
from django_quill.widgets import QuillWidget
# from modeltranslation.admin import TabbedTranslationAdmin
from .models import Students
from parler.admin import TranslatableAdmin

# Register your models here.
@admin.register(Students)
class StudentsAdmin(TranslatableAdmin):
    list_display = ('name', 'age')

    class Media:
        css = {
            'all': ('editor/admin/quill.css',)
        }
