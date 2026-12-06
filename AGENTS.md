# Agent instructions

## Scope
Maintain a one-page trilingual (kk, ru, en) personal website for Zhanerke Manapaly. Do not add login, forms, databases, photos, external scripts, external fonts or frameworks. Do not add facts that the owner has not confirmed (no invented achievements, projects or contact details). Do not publish phone number, home address, grades or documents.

## Commands
No build or install commands. Preview: open `src/index.html` in a browser. Deploy: upload `src/index.html`, `src/style.css`, `src/script.js` to `htdocs` on InfinityFree.

## Conventions
- Semantic HTML; each content block is a `<section data-section="...">` with one of: intro, education, subjects, activities, projects, plans, contact, privacy.
- Language buttons carry `data-testid="lang-kk"`, `lang-ru`, `lang-en`; switching also sets `<html lang>`, the title and the meta description.
- All translatable text lives in one translations object in `script.js`, referenced with `data-i18n`; keep kk, ru and en keys identical.
- `<meta charset="utf-8">`, viewport tag and a meaningful title on every page; every image has alt text.
- No horizontal scrolling at 375 px width.
- Keep animations off when the visitor prefers reduced motion.
- Every URL and asset uses HTTPS.
- Small commits with meaningful messages; record every AI exchange in `ai/`.

## Acceptance criteria
See `docs/requirements.csv` (FR, NFR, US and AC with Given / When / Then) and `docs/tests.csv`.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.