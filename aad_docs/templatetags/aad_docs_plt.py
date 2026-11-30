"""Template tags for AAD-docs' visual resources."""

from __future__ import annotations

from django import template
from django.apps import apps
from django.templatetags.static import static

from ..conf import get_settings

register = template.Library()


@register.simple_tag(takes_context=True)
def plt_css(context):
    """Canonical PLT design-system stylesheet URL for the page.

    Resolution order:

    1. ``AAD_DOCS["PLT_CSS"]`` — explicit override (static path or URL).
    2. The active django-dsadmin theme when dsadmin is installed: dsadmin's
       compiled themes are the canonical packaged PLT runtime resources
       (``dsadmin/static/dsadmin/css/themes/PROVENANCE.txt``), so AAD-docs
       does not need its own compiled build when both packages are present.
    3. The vendored ``docs-light`` build — standalone AAD-docs installs.
    """
    override = get_settings().get("PLT_CSS")
    if override:
        value = str(override)
        return value if value.startswith(("http://", "https://", "/")) else static(value)
    if apps.is_installed("dsadmin"):
        from dsadmin.themes import active_theme

        return active_theme(context.get("request")).url
    return static("aad_docs/vendor/plt-design-system.css")


@register.simple_tag(takes_context=True)
def plt_theme_name(context):
    """Value for the ``data-theme`` attribute on docs pages: the active dsadmin
    theme name when dsadmin is installed (one attribute contract across the
    platform), else AAD-docs' own ``brand`` theme."""
    if apps.is_installed("dsadmin"):
        from dsadmin.themes import active_theme

        return active_theme(context.get("request")).name
    return "brand"
