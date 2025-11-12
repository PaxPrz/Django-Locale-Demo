from django.db import models
from parler.admin import TranslatableQuerySet
from parler.models import TranslatableManager, TranslatableModel, TranslatedFields
from polymorphic.models import PolymorphicModel
from django.utils import timezone

# from ckeditor.fields import RichTextField
from ckeditor_uploader.fields import RichTextUploadingField
from polymorphic.managers import PolymorphicManager
from polymorphic.query import PolymorphicQuerySet


LONG_CHAR_FIELD_MAX_LENGTH = 2048
TEXT_FIELD_MAX_LENGTH = 2048


class BlogQuerySet(TranslatableQuerySet, PolymorphicQuerySet):
    pass


class BlogManager(PolymorphicManager, TranslatableManager):
    queryset_class = BlogQuerySet


# Create your models here.
class BaseBlog(PolymorphicModel, TranslatableModel):
    class Hemisphere(models.IntegerChoices):
        BOTH = 0, "Both"
        NORTH = 1, "North"
        SOUTH = 2, "South"

    published_date = models.DateTimeField(default=timezone.now)
    is_featured = models.BooleanField(default=False)
    featured_hemisphere = models.IntegerField(
        choices=Hemisphere.choices, default=Hemisphere.BOTH
    )
    only_on_hemisphere = models.IntegerField(
        choices=Hemisphere.choices, default=Hemisphere.BOTH
    )
    is_draft = models.BooleanField(default=False)
    objects = BlogManager()
    non_polymorphic = models.Manager()

    def __str__(self):
        return f"Blog: {self.get_real_instance().title}"

    class Meta:
        ordering = ["-published_date"]
        base_manager_name = "non_polymorphic"


class BlogCategory(TranslatableModel):
    translations = TranslatedFields(
        title=models.CharField(max_length=LONG_CHAR_FIELD_MAX_LENGTH)
    )

    def __str__(self) -> str:
        return self.title


class Article(BaseBlog):
    translations = TranslatedFields(
        title=models.CharField(
            max_length=LONG_CHAR_FIELD_MAX_LENGTH
        ),
        summary=models.TextField(
            max_length=TEXT_FIELD_MAX_LENGTH, null=True, blank=True
        ),
        content=RichTextUploadingField(),
        read_time=models.CharField(
            max_length=LONG_CHAR_FIELD_MAX_LENGTH
        ),
        conclusion=RichTextUploadingField(
            null=True, blank=True
        ),
    )
    image = (
        models.ImageField()
    )  # field to store image related to the article blog , all the image will get uploaded to blog_image directory
    category = models.ManyToManyField(
        BlogCategory, blank=True
    )  # explains which category content belongs to

    def __str__(self):
        return self.title
