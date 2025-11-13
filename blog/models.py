from django.db import models
from polymorphic.models import PolymorphicModel
from django.utils import timezone

# from ckeditor.fields import RichTextField
from ckeditor_uploader.fields import RichTextUploadingField
from polymorphic.managers import PolymorphicManager
from parler.models import TranslatableModel, TranslatedFields
from blog.managers import BlogManager


LONG_CHAR_FIELD_MAX_LENGTH = 2048
TEXT_FIELD_MAX_LENGTH = 2048


# Create your models here.
class BaseBlog(PolymorphicModel):
    class Hemisphere(models.IntegerChoices):
        BOTH = 0, "Both"
        NORTH = 1, "North"
        SOUTH = 2, "South"

    en_title = models.CharField(
        max_length=LONG_CHAR_FIELD_MAX_LENGTH
    )  # title of the content
    en_summary = models.TextField(
        max_length=TEXT_FIELD_MAX_LENGTH, null=True, blank=True
    )  # summary of the content what exactly this content is all about
    en_content = RichTextUploadingField()
    published_date = models.DateTimeField(default=timezone.now)
    is_featured = models.BooleanField(default=False)
    featured_hemisphere = models.IntegerField(
        choices=Hemisphere.choices, default=Hemisphere.BOTH
    )
    only_on_hemisphere = models.IntegerField(
        choices=Hemisphere.choices, default=Hemisphere.BOTH
    )
    is_draft = models.BooleanField(default=False)
    objects = PolymorphicManager()
    non_polymorphic = models.Manager()

    def __str__(self):
        return self.en_title

    class Meta:
        ordering = ["-published_date"]
        base_manager_name = "non_polymorphic"


class BlogCategory(TranslatableModel):
    translations = TranslatedFields(
        title = models.CharField(max_length=LONG_CHAR_FIELD_MAX_LENGTH)
    )
    en_title = models.CharField(max_length=LONG_CHAR_FIELD_MAX_LENGTH)

    def __str__(self) -> str:
        return self.en_title


class Article(BaseBlog, TranslatableModel):
    translations = TranslatedFields(
        title = models.CharField(max_length=LONG_CHAR_FIELD_MAX_LENGTH),
        summary = models.TextField(max_length=TEXT_FIELD_MAX_LENGTH, null=True, blank=True),
        content = RichTextUploadingField(),
        read_time = models.CharField(max_length=LONG_CHAR_FIELD_MAX_LENGTH),
        conclusion = RichTextUploadingField(null=True, blank=True),
    )
    image = (
        models.ImageField()
    )  # field to store image related to the article blog , all the image will get uploaded to blog_image directory
    en_read_time = models.CharField(
        max_length=LONG_CHAR_FIELD_MAX_LENGTH
    )  # approx time estimated to read this blog
    category = models.ManyToManyField(
        BlogCategory, blank=True
    )  # explains which category content belongs to
    en_conclusion = RichTextUploadingField(
        null=True, blank=True
    )  # conclusion for tutorial blog
    objects = BlogManager()

    def __str__(self):
        return self.en_title
