from django.db import models


class Category(models.Model):
    title = models.CharField(
        max_length=100,
        verbose_name="نام دسته"
    )

    slug = models.SlugField(
        unique=True
    )

    def __str__(self):
        return self.title


class Post(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="posts",
        verbose_name="دسته بندی"
    )

    title = models.CharField(
        max_length=250,
        verbose_name="عنوان مقاله"
    )

    slug = models.SlugField(
        unique=True,
        verbose_name="آدرس مقاله"
    )

    short_description = models.TextField(
        max_length=500,
        verbose_name="خلاصه مقاله"
    )

    content = models.TextField(
        verbose_name="متن مقاله"
    )

    image = models.ImageField(
        upload_to="blog/",
        verbose_name="تصویر مقاله"
    )

    author = models.CharField(
        max_length=100,
        default="Admin",
        verbose_name="نویسنده"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = [
            "-created_at"
        ]

        verbose_name = "مقاله"

        verbose_name_plural = "مقالات"

    def __str__(self):
        return self.title
