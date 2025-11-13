from django.contrib import admin
from django_quill.fields import QuillField
from django_quill.widgets import QuillWidget
from .models import Students

# Register your models here.
@admin.register(Students)
class StudentsAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'details')

    class Media:
        css = {
            'all': ('editor/admin/quill.css',)
        }
