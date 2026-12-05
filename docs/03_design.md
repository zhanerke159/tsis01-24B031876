# Design

## Sitemap and wireframes
Single page with eight sections. Sitemap: [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd). Desktop and mobile wireframes: [`diagrams/wireframes.md`](diagrams/wireframes.md).

## UML diagrams
- Sequence diagram (language switching): [`diagrams/sequence_language_switch.mmd`](diagrams/sequence_language_switch.mmd)
- Component diagram: [`diagrams/component.mmd`](diagrams/component.mmd)

Both are editable Mermaid sources.

## Architecture and page structure
A static site of three files uploaded to InfinityFree `htdocs`:
- `index.html`: semantic structure (header with navigation and language buttons, main with eight `<section data-section="...">`, footer). Visible text is filled from translations through `data-i18n` attributes.
- `style.css`: layout, spacing, one accent color, light and dark mode through `prefers-color-scheme`, reduced-motion rules.
- `script.js`: the translations object for kk, ru and en, the language switcher, and IntersectionObserver code for the section reveal and current-section highlight.

No framework, no build step, no backend, no external scripts or fonts. Content (translations object) is separate from presentation (CSS).

## Navigation
Anchor links in a sticky header jump to sections; links wrap on small screens so nothing is hidden. The link of the section in view is highlighted.

## Language switching
Three buttons marked `data-testid="lang-kk"`, `lang-ru`, `lang-en` are visible on the page at all times. A click replaces all `data-i18n` text, sets `<html lang>`, the page title and the meta description, and sets `aria-pressed` on the active button.

## Storage
Only the chosen language code is stored in the browser's `localStorage`, inside try/catch so the site still works if storage is blocked. No cookies, no server, no visitor data.

## Design decisions and trade-offs
| # | Decision | Alternatives | Trade-off |
|---|---|---|---|
| D-01 | One page with client-side translations object | Three separate pages (kk/ru/en) or a server with PHP | Pro: one file to maintain, instant switching, no language lost on navigation. Con: translations load together, and search engines see one URL for all languages |
| D-02 | Remember language in `localStorage` | Language in the URL (`?lang=`) or no memory | Pro: simple, no server. Con: a shared link always opens in the default (English) unless the visitor has chosen another; storage can be blocked |
| D-03 | System fonts and inline SVG, no libraries | Web fonts, icon libraries, a CSS framework | Pro: fast, works offline, no licenses or external requests, HTTPS-safe. Con: less distinctive typography |
| D-04 | Reveal animation on scroll with a reduced-motion switch-off | No animation | Pro: nicer experience as the assignment encourages. Con: content below the screen starts hidden until scrolled; mitigated by showing everything when reduced motion is on or JavaScript is off |

## Reused components
None. No third-party libraries, fonts, images or icons are used; the Vite scaffold that Bolt created was not shipped. See `LICENSES.md`.