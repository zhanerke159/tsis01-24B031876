---
id: 1
date: 2026-12-03
tool: Claude (claude.ai)
model: Claude Sonnet 5.5
stage: planning
---
## Prompt summary
Asked Claude to help with the TSIS #01 assignment: explain the task, plan the work, write the requirements and a first prompt for Bolt that saves free tokens.

## Exact prompt
My messages (Russian) included the assignment PDFs and template, my details (student ID, name, school, year, hobbies, project links, subjects, plans, contact link, English as main language, Kazakh as native language, Bolt and Lovable) and the questions "объясни сначала саму задачу", "давай промпты так чтобы мы не зря расходывали токены".


## Complete response
Хорошо. Экономия токенов в Bolt строится на трёх правилах:

Один подробный первый промпт, чтобы Bolt не переделывал структуру.
Дальше только маленькие точечные правки.
Не просить «улучши дизайн» и не просить Bolt писать документы, это тратит токены впустую. Документы делаю я.

Про «Tuesday 13:00–16:00»: вторник, 8 декабря, уже после дедлайна (6 декабря). Если это время занятия или чекпоинта, сначала спросите преподавателя, можно ли пройти чекпоинты раньше. Это важно, потому что они входят в сдачу.

Промпт 1 (главный, вставьте целиком)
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
Промпт 2 (только если что-то не так)

Берите только нужную строку:

Fix only: <конкретная проблема>. Do not change anything else.
On a 375px screen the page scrolls horizontally. Find the cause and fix only that.
Kazakh text for the <section> is wrong; replace with: <ваш исправленный текст>.
Промпт 3 (ревью, один раз, когда сайт готов)
Review the current code only (do not edit yet) against: accessibility, mobile layout at 375px, translation completeness for kk/ru/en, security (no secrets, https only), maintainability. Give a numbered list of the 5 most important findings, each with file and line.

Результат ревью пригодится для docs/05_ai_review.md: по заданию нужно 3 принятых, 1 исправленное и 1 отклонённое предложение, и каждое проверяйте сами.

## Output used
The task explanation, the plan (repository, hosting, documents, checkpoints) and the first Bolt prompt; later `requirements.csv` and `01_requirements.md`.

## Problems found
Claude first said that "Tuesday 13:00-16:00" is a class time, not a group. The updated Submission Guide shows the group value is exactly "Tue, 13 - 16". Claude also first said submission.json is attached to the form; the updated guide says to commit it before the v1.0 tag.

## Changes made
Group set to "Tue, 13 - 16" in submission.json, README.md and 01_requirements.md; submission.json is committed in the repository root before the tag.

## Verification sources
TSIS #01 Submission Guide (updated), Lesson 14 TSIS 01 PDF, tsis01-template.zip, teacher's written reply about checkpoints.