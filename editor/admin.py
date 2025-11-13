from django.contrib import admin
from django_quill.fields import QuillField
from django_quill.widgets import QuillWidget
from modeltranslation.admin import TabbedTranslationAdmin
from .models import Students

# Register your models here.
@admin.register(Students)
class StudentsAdmin(TabbedTranslationAdmin, admin.ModelAdmin):
    list_display = ('name', 'age', 'details')

    # class Media:
    #     css = {
    #         'all': ('editor/admin/quill.css',)
    #     }
