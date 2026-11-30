"""Docs inside the django-dsadmin site shell (aad_docs/integrations/dsadmin.html)."""
from __future__ import annotations

import pytest
from django.conf import settings
from django.template.loader import render_to_string
from django.test import override_settings
from django.test.client import RequestFactory


def test_standalone_page_still_renders_its_own_layout(client) -> None:
    html = client.get("/docs/").content.decode("utf-8")
    assert "plt-docs__header" in html
    assert "plt-doc-node" in html  # docs_content reaches the standalone base


def test_shell_wraps_docs_content_in_the_dsadmin_layout() -> None:
    pytest.importorskip("dsadmin")
    from django.contrib.auth.models import AnonymousUser

    with override_settings(INSTALLED_APPS=[*settings.INSTALLED_APPS, "dsadmin"]):
        request = RequestFactory().get("/docs/")
        request.user = AnonymousUser()
        html = render_to_string(
            "aad_docs/integrations/dsadmin.html",
            {"tree": [], "configured_languages": ["en", "es"], "active_language": "en", "scripts": []},
            request=request,
        )
    assert 'id="ds-sidebar"' in html
    assert "dsadmin/css/themes/admin.css" in html
    assert "aad_docs/dsadmin.css" in html
    assert 'id="aad-docs-outline"' in html
    assert "aad_docs/outline.js" in html
    assert "plt-docs__header" not in html
