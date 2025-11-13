from modeltranslation.translator import register, TranslationOptions
from .models import BaseBlog, Article, BlogCategory


@register(BaseBlog)
class BaseBlogTR(TranslationOptions):
    fields = ('title', 'summary', 'content')


@register(Article)
class ArticleTR(TranslationOptions):
    fields = ('read_time', 'conclusion')


@register(BlogCategory)
class BlogCategoryTR(TranslationOptions):
    fields = ('title',)
