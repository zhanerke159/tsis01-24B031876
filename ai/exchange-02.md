---
id: 2
date: 2026-12-03
tool: Bolt (bolt.new), Standard mode
model: not shown by Bolt
stage: implementation
---
## Prompt summary
Gave Bolt one detailed first prompt (static site, three languages, required data attributes, eight sections, accessibility and security rules) to generate the first version.

## Exact prompt
Build a personal portfolio website for a university student as a STATIC site: plain HTML, CSS and vanilla JavaScript only. No React, no build step, no backend, no npm packages. Output must be an index.html plus style.css and script.js that can be uploaded to a web host as-is.

OWNER: Zhanerke Manapaly, third-year student, School of Information Technology and Engineering, Kazakh-British Technical University (KBTU).

LANGUAGES: Kazakh (kk), Russian (ru), English (en). Default is English. Put all text in one JS object (translations) and render it with data-i18n attributes. Three buttons on every page: data-testid="lang-kk", data-testid="lang-ru", data-testid="lang-en". Switching must update <html lang>, <title>, the meta description and all visible text, and remember the choice in localStorage inside try/catch. Mark the active button with aria-pressed.

SECTIONS (one page, each as <section> with the data-section attribute and an id):
- intro: name + one-sentence introduction
- education: KBTU, School of IT and Engineering, 3rd year. Previous school: "not published on this site"
- subjects: Flutter; Programming Principles; Algorithms and Data Structures (ADS)
- activities: hobbies are drawing and reading books. Achievements: "none listed yet"
- projects: two cards with links: Web project https://github.com/zhanerke159/Web-project and Machine learning midterm notebook https://github.com/zhanerke159/ML/blob/main/Midterm%20ML.ipynb
- plans: wants to build a career in software and technology and be successful in her field
- contact: only GitHub https://github.com/zhanerke159
- privacy: short statement: only chosen details are published; no phone, address, grades or documents; no visitor data collected

TECHNICAL RULES: <meta charset="utf-8">, viewport meta, meaningful title. Semantic HTML (header, nav, main, section, footer). All images need alt text (use no images unless needed). No horizontal scrolling at 375px width. Visible keyboard focus, good contrast, respect prefers-reduced-motion. Navigation links wrap on mobile; do not hide the language buttons. All external URLs must be https. No lorem ipsum, no invented facts, no fake achievements, no placeholder text, no unused code.

DESIGN: clean, minimal, readable, one accent color, light and dark mode via prefers-color-scheme. One subtle load animation at most.

Write all Kazakh and Russian text carefully and naturally. Do not ask me questions; make reasonable choices and build it.

## Complete response
Your portfolio site is ready — three files (index.html, style.css, script.js) you can upload to any web host as-is, with no build tools needed.

What it includes:
- All eight sections in order: intro, education, subjects, activities, projects (with links to your two GitHub items), plans, contact (GitHub only), and a privacy note.
- Kazakh, Russian and English text written naturally in all three languages, with three always-visible language buttons (KK / RU / EN) that update the page title, description, and every visible string, remember your choice between visits, and mark the active one for screen readers.
- Clean, minimal design with a single green accent color that adapts automatically to light and dark mode, a subtle fade-in on the intro only, readable text with a sticky section menu, and keyboard focus outlines.
- Mobile-friendly: the nav links wrap and nothing is hidden at phone width; no images are used, so there's nothing to slow it down.

I removed the old starter files that the site no longer used, and verified the page structure and the code's syntax. To publish, just upload the three files to your web host.

(Transcribed from my screenshot of the Bolt chat; replace with the exact text if it differs.)

## Output used
The three generated files index.html, style.css and script.js as the first usable version (screenshots saved in docs/evidence/).

## Problems found
Bolt left Vite scaffold files (package.json, package-lock.json, .bolt) in the project; the code contained social-preview meta tags pointing to bolt.new; the Kazakh text had a typo and an unnatural phrase; Bolt wrote the descriptions of my projects from their names, so they needed checking.

## Changes made
Scaffold files were not copied into src/; the other problems were fixed in exchange 3.

## Verification sources
Reading the generated code; running the page in a browser; comparing the sections with the requirements.