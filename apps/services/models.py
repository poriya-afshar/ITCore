from django.db import models


class Service(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name="عنوان خدمت"
    )

    slug = models.SlugField(
        unique=True,
        verbose_name="آدرس صفحه"
    )

    short_description = models.CharField(
        max_length=250,
        verbose_name="توضیح کوتاه"
    )

    description = models.TextField(
        verbose_name="توضیحات کامل"
    )

    icon = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="آیکون"
    )

    image = models.ImageField(
        upload_to="services/",
        blank=True,
        null=True,
        verbose_name="تصویر"
    )

    order = models.PositiveIntegerField(
        default=0,
        verbose_name="ترتیب نمایش"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["order", "title"]
        verbose_name = "خدمت"
        verbose_name_plural = "خدمات"

    def __str__(self):
        return self.title
