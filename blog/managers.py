from parler.managers import TranslatableManager, TranslatableQuerySet
from polymorphic.managers import PolymorphicManager
from polymorphic.query import PolymorphicQuerySet


class BlogQuerySet(TranslatableQuerySet, PolymorphicQuerySet):
    pass

class BlogManager(PolymorphicManager, TranslatableManager):
    queryset_class = BlogQuerySet
