---
id: 3
date: 2026-12-04
tool: Bolt (bolt.new), Standard mode
model: not shown by Bolt
stage: refactoring
---
## Prompt summary
One combined prompt: remove the social-preview tags, correct Kazakh and Russian wording, and improve the visual design (hero, chips, cards, current-section highlight, reduced motion).

## Exact prompt
Make these edits. Keep it a static site (index.html, style.css, script.js, no frameworks, no build step, no external fonts, scripts, images or CDNs). Keep ALL existing data-testid, data-section, id, data-i18n attributes, the translations object and the language-switching logic working exactly as now.

FIXES
1. index.html: remove the og:image, twitter:card and twitter:image meta tags.
2. script.js Kazakh: "мансап құып" -> "мансап құрып"; "орта мерзімді жұмыс" -> "аралық жұмыс" (also in the ML project title and description); privacy heading "Құпиялық" -> "Құпиялылық"; replace "Қазақ-Британ" with "Қазақстан-Британ" everywhere.
3. script.js Russian: contact heading "Связь" -> "Контакты".

DESIGN (make it look polished and personal, still minimal)
- Hero (intro section): larger name (clamp font size), a short tagline below, a hand-drawn style wavy underline under the name made with inline SVG in the accent color, and a soft subtle gradient background behind the hero. Do not add photos.
- Typography: a clear scale, a serif stack (Georgia, "Times New Roman", serif) for headings and system-ui for body, generous line height and spacing between sections.
- Subjects and hobbies: show them as rounded chips/tags instead of plain bullet lists.
- Education, plans, privacy: put each in a clean card with a thin accent left border.
- Project cards: soft shadow, hover lift of 2px, link shown as a button-style link with an arrow.
- Section headings: small accent number or small inline SVG icon before each heading (inline SVG only, aria-hidden="true").
- Nav: highlight the current section link using IntersectionObserver; add scroll-margin-top to sections so the sticky header does not cover headings.
- Language buttons: at least 44px touch height, clear active state.
- Reveal: sections fade/slide in once when scrolled into view with IntersectionObserver; disable all animation under prefers-reduced-motion.
- Keep light and dark mode via prefers-color-scheme, one accent color, WCAG AA contrast.

CONSTRAINTS: no horizontal scroll at 375px width, all text real (no lorem ipsum, no invented facts), semantic HTML, no unused CSS or JS. Do not add new sections or features. Do not ask questions.

## Complete response

I'll read the current files, then apply the text fixes and design updates.


Read current site files
Now I'll rewrite the three files with the text fixes and the design updates.


4
0123456789
actions taken
All text fixes are in. Now the stylesheet and the scroll/reveal behavior in script.js.


5
0123456789
actions taken
All edits are done, and everything is verified: the text fixes are applied, the JavaScript syntax checks pass, and all 34 text bindings, three language buttons, and eight sections are intact.

What changed:

Text fixes: the Kazakh word for "building a career" and the ML project wording now read naturally ("аралық жұмыс" instead of the literal "midterm work"), the privacy heading is spelled correctly, the university name uses the proper Kazakh form everywhere, and the Russian contact heading now says "Контакты". The social preview meta tags were removed.
Polished design: your name now sits in a hero with a large serif heading, a hand-drawn wavy underline in the accent green, and a soft tinted background. Headings use Georgia serif, subjects and hobbies appear as rounded tags, and education, plans and privacy sit in cards with a thin accent edge. Project cards lift slightly on hover and their links look like buttons with an arrow.
** nicer navigation and motion**: the menu highlights the section you're currently viewing, headings aren't hidden under the sticky header when you click a link, and sections fade in once as you scroll — all of that animation switches off automatically for people who prefer reduced motion.
The site stays fully static — just the same three files to upload. One note: I couldn't visually test it in a browser from here, so it's worth a quick look at the hero and cards on your phone width.

## Output used
The updated index.html, style.css and script.js (version with design), now in src/.

## Problems found
The scroll-reveal effect keeps sections below the screen invisible until they are scrolled into view; this could hide content from a script that does not scroll (risk accepted or removed: see 05_ai_review.md).

## Changes made
Fixes were applied: the tags are gone, "құрып", "аралық жұмыс", "Құпиялылық", "Қазақстан-Британ" and the Russian "Контакты" are in script.js.

## Verification sources
Search of the new files for the old strings; browser check of language switching and 375 px width; KBTU official name.