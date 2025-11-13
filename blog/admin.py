from django.contrib import admin
from polymorphic.admin import (
    PolymorphicParentModelAdmin,
    PolymorphicChildModelAdmin,
    PolymorphicChildModelFilter,
)
from django.conf import settings
from django.urls import reverse
from django.utils.html import format_html
from .models import BaseBlog, Article, BlogCategory
from parler.admin import TranslatableAdmin

# Register your models here.

class BaseBlogAdmin(PolymorphicParentModelAdmin):
    base_model = BaseBlog
    list_filter = (
        PolymorphicChildModelFilter,
    )
    child_models = (
        Article,
    )
    search_fields = (
        "en_title",
    )
    list_display = [
        "en_title",
        "published_date",
        "is_featured",
        "featured_hemisphere",
        "only_on_hemisphere",
        "is_draft",
    ]

    @admin.display(description="Category")
    def blog_category(self, obj):
        return obj.get_real_concrete_instance_class().__name__

    def blog_url(self, obj):
        if obj:
            detail_url = settings.HOST_URL
            return format_html(
                '<a href="{}" target="_blank">{}</a>', detail_url, detail_url
            )
        return None


class BaseBlogChildAdmin(TranslatableAdmin, PolymorphicChildModelAdmin):
    base_model = BaseBlog

    base_fieldsets = (
        (
            "Base fields",
            {
                "fields": (
                    "en_title",
                    "en_content",
                    "en_summary",
                    "is_draft",
                ),
            },  # define all the field of base class
        ),
    )

    search_fields = ["en_title", "category__en_title"]
    list_display = ("en_title", "blog_url", "is_featured", "is_draft")

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        return form

    def blog_url(self, obj):
        if obj:
            detail_url = settings.HOST_URL
            return format_html(
                '<a href="{}" target="_blank">{}</a>', detail_url, detail_url
            )
        return None


class ArticleAdmin(BaseBlogChildAdmin):
    inlines = []



admin.site.register(BaseBlog, BaseBlogAdmin)
admin.site.register(Article, ArticleAdmin)
admin.site.register(BlogCategory)
