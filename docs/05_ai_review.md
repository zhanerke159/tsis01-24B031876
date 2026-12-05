# Agentic review

Reviewer: Claude (claude.ai), review of the Bolt-generated code against requirements, security, accessibility and maintainability (see `ai/exchange-06.md`). Every finding below was checked by me in the code or in a browser.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Remove the og:image and twitter:* meta tags that point to the Bolt server | accepted | They load a platform image that is not mine and are an external asset | src/index.html (commit: _fill in_), exchange-03 |
| R-02 | Fix Kazakh wording: "құып" to "құрып", "орта мерзімді" to "аралық", "Құпиялық" to "Құпиялылық", "Қазақ-Британ" to "Қазақстан-Британ" | accepted | The original had a typo and unnatural wording; I read the new text as a Kazakh speaker | src/script.js (commit: _fill in_), T-02 |
| R-03 | Russian contact heading "Связь" to "Контакты" so it matches the menu | accepted | Consistent terminology across the site | src/script.js (commit: _fill in_) |
| R-04 | Do not ship the Vite scaffold files (package.json, package-lock.json, .bolt) in src/ | accepted | They are unused packages; the site is three static files | src/ contains only index.html, style.css, script.js |
| R-05 | Remove the scroll-reveal animation because content below the screen starts hidden | rejected | The animation improves the look and the assignment encourages animation; all sections are present in the page (automated check) and are shown at once when the visitor prefers reduced motion | src/style.css (.reveal), src/script.js, T-01 to T-09, T-18 |
| R-06 | Use the same word in the menu and the heading for hobbies and achievements | accepted | The English menu said "Activities" while the heading said "Hobbies and achievements"; Kazakh and Russian already used "Хобби", so I changed the English menu label to "Hobbies" | src/script.js nav.activities (commit: _fill in_) |
| R-07 | Check the descriptions of the two projects written by Bolt against my repositories | corrected | The web project description ("a study project in web development") is correct. The machine learning description was vague, so I rewrote it in all three languages as a notebook from the midterm assignment of my machine learning course | src/script.js projects.mlDesc (commit: _fill in_) |

Totals: 5 accepted, 1 corrected, 1 rejected. Fill in the commit hashes after committing (`git log --oneline`).