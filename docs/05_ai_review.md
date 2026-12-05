# Agentic review

Reviewer: Claude (claude.ai), review of the Bolt-generated code against requirements, security, accessibility and maintainability (see `ai/exchange-06.md`). Every finding below was checked by me in the code or in a browser.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Remove the og:image and twitter:* meta tags that point to the Bolt server | accepted | They load a platform image that is not mine and are an external asset | src/index.html (commit: _fill in_), exchange-03 |
| R-02 | Fix Kazakh wording: "құып" to "құрып", "орта мерзімді" to "аралық", "Құпиялық" to "Құпиялылық", "Қазақ-Британ" to "Қазақстан-Британ" | accepted | The original had a typo and unnatural wording; I read the new text as a Kazakh speaker | src/script.js (commit: _fill in_), T-02 |
| R-03 | Russian contact heading "Связь" to "Контакты" so it matches the menu | accepted | Consistent terminology across the site | src/script.js (commit: _fill in_) |
| R-04 | Do not ship the Vite scaffold files (package.json, package-lock.json, .bolt) in src/ | accepted | They are unused packages; the site is three static files | src/ contains only index.html, style.css, script.js |
| R-05 | Remove the scroll-reveal animation because content below the screen starts hidden | _OWNER: decide: accepted / corrected / rejected_ | _OWNER: write your own reason_ | _fill in_ |
| R-06 | Use the same word in the menu and the heading for hobbies and achievements | _OWNER: decide_ | _OWNER: write your own reason_ | id: 6 date: 2026-12-05 tool: Claude (claude.ai) model: Sonnet 5,5 stage: review|
| R-07 | Check the descriptions of the two projects written by Bolt against my repositories | _OWNER: decide, e.g. corrected if you changed the wording_ | _OWNER: write your own reason_ | _fill in_ |

**Rule from the assignment:** the table must contain at least 3 accepted (R-01 to R-04 are accepted), 1 corrected and 1 rejected suggestion. Decide R-05 to R-07 yourself and honestly; if you accept all of them, ask Claude for another review round and record a real corrected and a real rejected one. Remove the instruction lines in italics when done.