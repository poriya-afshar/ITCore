import bleach
from django import template
from django.utils.safestring import mark_safe


register = template.Library()

ALLOWED_TAGS = {
    "a", "blockquote", "br", "code", "em", "figcaption", "figure",
    "h2", "h3", "hr", "li", "ol", "p", "pre", "strong", "table",
    "tbody", "td", "th", "thead", "tr", "ul",
}
ALLOWED_ATTRIBUTES = {
    "a": ["href", "title"],
}


@register.filter
def sanitize_html(value):
    cleaned = bleach.clean(
        value or "",
        tags=ALLOWED_TAGS,
        attributes=ALLOWED_ATTRIBUTES,
        protocols={"http", "https", "mailto"},
        strip=True,
    )
    return mark_safe(cleaned)