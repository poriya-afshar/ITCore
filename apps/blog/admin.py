from django.contrib import admin
from .models import Post, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {
        "slug": (
            "title",
        )
    }


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    fieldsets = (
        (
            "اطلاعات مقاله",
            {
                "fields": ("category", "title", "slug", "short_description", "image", "author", "is_active"),
            },
        ),
        (
            "محتوای مقاله",
            {
                "fields": ("content",),
                "description": "از HTML معنایی مانند h2، h3، p، ul، ol، strong، em، blockquote، pre و code استفاده کنید. تگ‌های script، style و iframe حذف می‌شوند.",
            },
        ),
    )
    list_display = (
        "title",
        "category",
        "author",
        "is_active",
        "created_at",
    )

    list_filter = (
        "category",
        "is_active",
    )

    search_fields = (
        "title",
        "content",
    )

    prepopulated_fields = {
        "slug": (
            "title",
        )
    }
