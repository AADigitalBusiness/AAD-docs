# 0017 · One canonical packaged source for PLT design-system resources

Read this page to know where the compiled PLT design-system stylesheets a Django project loads come from when AAD-docs and django-dsadmin are both installed.

**Status:** Proposed · 2026-11-29. Awaiting owner acceptance.

## Context

Two compiled builds of `@playlovetoys/design-system` existed side by side:
AAD-docs vendored a `docs-light` build at `aad_docs/static/aad_docs/vendor/plt-design-system.css` (pinned in `plt-design-system.PROVENANCE.txt`), while django-dsadmin compiles one full stylesheet per PLT theme into `dsadmin/static/dsadmin/css/themes/*.css` (pinned in its `PROVENANCE.txt`). A host project that installs both therefore carried two copies of the same design system, and host code referenced the AAD-docs vendor path directly to style its own pages.

The design system itself is proprietary to PlayLoveToys (`PlayLoveToys/PLT-design-system`); neither AAD-docs nor django-dsadmin modifies it.

## Decision

- **django-dsadmin's compiled themes are the canonical packaged runtime resources** of the PLT design system: it is the presentation engine of the platform, it already ships the per-theme builds, and its `dsadmin.themes` API resolves the active theme per request.
- AAD-docs loads the active dsadmin theme on its pages when dsadmin is installed (`{% plt_css %}` in `aad_docs/base.html`), so docs follow the same theme selection as every other surface.
- The vendored `docs-light` build stays only as the **standalone fallback** for AAD-docs installs without dsadmin; it is no longer referenced by host projects.
- `AAD_DOCS["PLT_CSS"]` forces a custom stylesheet (static path or URL) when a project needs its own build.

## Consequences

- One compiled PLT artifact per project at runtime; theme switching (dsadmin navbar picker, `dsadmin.themes.active_theme`) applies to `/docs/` too.
- Standalone AAD-docs behavior is unchanged (fallback + existing provenance file).
- The upstream `PlayLoveToys/PLT-design-system` repository is untouched; any change to the design system itself belongs to its owner.
