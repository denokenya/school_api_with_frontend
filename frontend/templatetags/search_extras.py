from django import template
from django.utils.safestring import mark_safe
import re

register = template.Library()


@register.filter(is_safe=True)
def highlight(value, query):
    """Wrap case-insensitive occurrences of `query` in <mark> tags.

    value: string to search in
    query: search term (may contain multiple words)
    """
    if not value or not query:
        return value

    try:
        text = str(value)
    except Exception:
        return value

    # Escape query for regex and split into words to highlight each
    terms = [re.escape(t) for t in query.split() if t]
    if not terms:
        return value

    pattern = re.compile(r'(' + r'|'.join(terms) + r')', flags=re.IGNORECASE)

    def _wrap(m):
        return f"<mark>{m.group(0)}</mark>"

    highlighted = pattern.sub(_wrap, text)
    return mark_safe(highlighted)
