# Field Notes contributor instructions

## Scope

Maintain the static TSIS #01 portfolio in `src/` and the traceability of the course deliverables. The public site covers introduction, education, subjects, activities, projects, plans, contact, and privacy.

## Commands

Use `python3 -m http.server 3000 --directory src` from the repository root. Follow the documented browser checks in `docs/04_testing.md`. The deployed folder is the contents of `src/`.

## Conventions

Use UTF-8, semantic HTML, plain CSS and JavaScript, and relative local asset paths. Keep translation keys aligned across `kk`, `ru`, and `en`. Preserve public anchors, `data-section` markers, and the automated-check `data-testid` selectors. Verify all personal claims and consult the content inventory before publication. Keep private data and credentials out of the source and Git history.

## Acceptance criteria

Every language renders the eight sections and updates document metadata and accessible names. Keyboard tabs, focus indicators, the skip link, and section links work. A 375 px viewport fits without horizontal scrolling. English content and anchors work without JavaScript. The publication check uses the real InfinityFree HTTPS URL.
