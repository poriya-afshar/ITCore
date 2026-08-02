from django.db import models


class Portfolio(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name="عنوان پروژه"
    )

    slug = models.SlugField(
        unique=True,
        verbose_name="آدرس پروژه"
    )

    short_description = models.CharField(
        max_length=250,
        verbose_name="توضیح کوتاه"
    )

    description = models.TextField(
        verbose_name="توضیحات کامل"
    )

    image = models.ImageField(
        upload_to="portfolio/",
        verbose_name="تصویر پروژه"
    )

    category = models.CharField(
        max_length=100,
        verbose_name="دسته بندی"
    )

    technologies = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="تکنولوژی‌های استفاده شده"
    )

    project_url = models.URLField(
        blank=True,
        verbose_name="لینک پروژه"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="فعال"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-created_at"]

        verbose_name = "نمونه کار"

        verbose_name_plural = "نمونه کارها"

    def __str__(self):
        return self.title
