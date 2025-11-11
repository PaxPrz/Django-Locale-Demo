from modeltranslation.translator import register, TranslationOptions
from .models import Students


@register(Students)
class StudentsTR(TranslationOptions):
    fields = ('name', 'details')
