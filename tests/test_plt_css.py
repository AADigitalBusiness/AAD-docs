"""PLT_CSS resolution (decision 0017): the active dsadmin theme is the
canonical packaged PLT source when django-dsadmin is installed; the vendored
docs-light build is the standalone fallback; AAD_DOCS["PLT_CSS"] overrides."""

from __future__ import annotations

import pytest
from django.conf import settings
from django.template import RequestContext, Template
from django.test import override_settings
from django.test.client import RequestFactory


def render_plt_css() -> str:
    request = RequestFactory().get("/docs/")
    return Template("{% load aad_docs_plt %}{% plt_css %}").render(RequestContext(request, {}))


def test_vendored_fallback_without_dsadmin() -> None:
    assert "dsadmin" not in settings.INSTALLED_APPS
    assert render_plt_css() == "/static/aad_docs/vendor/plt-design-system.css"


def test_explicit_override_static_path() -> None:
    with override_settings(AAD_DOCS={"PLT_CSS": "acme/brand.css"}):
        assert render_plt_css() == "/static/acme/brand.css"


def test_explicit_override_url() -> None:
    with override_settings(AAD_DOCS={"PLT_CSS": "https://cdn.example.com/x.css"}):
        assert render_plt_css() == "https://cdn.example.com/x.css"


def test_dsadmin_active_theme_when_installed() -> None:
    pytest.importorskip("dsadmin")
    with override_settings(INSTALLED_APPS=[*settings.INSTALLED_APPS, "dsadmin"]):
        assert render_plt_css() == "/static/dsadmin/css/themes/admin.css"


def test_demo_page_uses_vendor_css_without_dsadmin(client) -> None:
    html = client.get("/docs/").content.decode("utf-8")
    assert "aad_docs/vendor/plt-design-system.css" in html


def test_plt_theme_name_tag() -> None:
    from django.template import RequestContext, Template

    request = RequestFactory().get("/docs/")
    tpl = Template("{% load aad_docs_plt %}{% plt_theme_name %}")
    assert tpl.render(RequestContext(request, {})) == "brand"  # no dsadmin in demo
    pytest.importorskip("dsadmin")
    with override_settings(INSTALLED_APPS=[*settings.INSTALLED_APPS, "dsadmin"]):
        assert tpl.render(RequestContext(request, {})) == "admin"
