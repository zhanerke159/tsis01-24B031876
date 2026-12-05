# Testing, security and quality

Test list with steps, expected and actual results: [`tests.csv`](tests.csv). Evidence: `docs/evidence/`.

## Summary
18 tests defined; 12 executed so far, 12 PASS, 0 FAIL. Tests marked "not run yet" in the table below are still open and must be filled in `tests.csv` only after I really run them.

## Automated checks
Playwright with Chromium on the three site files (script: `docs/evidence/automated_check.py`, output: `docs/evidence/automated_check_output_2026-12-06.json`). Checked at 375 px and 1280 px: language switching kk/ru/en (html lang, title, empty text blocks, aria-pressed), language remembered after reload, no horizontal scrolling, eight `data-section` blocks, images without alt, external links over HTTPS, no `http://` in the page, no script errors.

The check was run on the three files of `src/` as committed in the repository (the downloaded repository archive), so the results describe the real submitted code. The 375 px check still has to be repeated on a real phone (T-10).

## Manual tests
- T-13: I opened the deployed site on desktop in Kazakh over HTTPS; Kazakh letters displayed correctly (screenshot of 2026-12-05 13:59).
- T-17: one friend (Tester A) opened the site on an iPhone in Safari and told me everything works; no problems reported. I did not record timing per task.
- T-04 and T-14 (2026-12-06): I read the education section and the Russian and English versions on the deployed site and kept screenshots.
- Open: T-06, T-08, T-10, T-15, T-16, T-18.

## Traceability: acceptance criteria to tests
| AC | User story | Tests | Result |
|---|---|---|---|
| AC-01 | US-01 | T-01, T-14 | T-01: PASS, T-14: PASS |
| AC-02 | US-02 | T-02, T-13 | T-02: PASS, T-13: PASS |
| AC-03 | US-01 | T-03 | T-03: PASS |
| AC-04 | US-03 | T-04 | T-04: PASS |
| AC-05 | US-04 | T-05 | T-05: PASS |
| AC-06 | US-05 | T-06 | T-06: not run yet |
| AC-07 | US-06 | T-07 | T-07: PASS |
| AC-08 | US-07 | T-08 | T-08: not run yet |
| AC-09 | US-02 | T-09, T-10 | T-09: PASS, T-10: not run yet |

## Defects found and corrections
| # | Defect | How found | Correction |
|---|---|---|---|
| 1 | Social-preview meta tags pointed to the Bolt server | Code review | Tags removed (exchange 03) |
| 2 | Typo and unnatural phrases in Kazakh text | Reading the translations | Corrected: "құрып", "аралық жұмыс", "Құпиялылық", "Қазақстан-Британ" |
| 3 | Russian contact heading "Связь" differed from the menu "Контакты" | Reading the translations | Changed to "Контакты" |
| 4 | Vite scaffold files from Bolt (package.json, package-lock.json, .bolt) not needed | File review | Not copied to `src/` |
| 5 | Bolt publish failed because the site files were in a `src/` folder | Bolt deployment log | Bolt moved the files to the project root; repository keeps `src/` |
| 6 | New InfinityFree domain did not open for several minutes (ERR_CONNECTION_TIMED_OUT at 13:51, opened at 13:59) | Browser | Waited for DNS; recorded as a hosting limitation |
| 7 | The site opened on Wi-Fi but not on my mobile internet | My own test, 2026-12-05 | **Open**: cause not known (possibly DNS or the operator); recorded in known limitations and to be retested |

## Security and dependability review
| Area | Review |
|---|---|
| HTTPS | Site opens over HTTPS on InfinityFree; all three external links use HTTPS; no `http://` assets (T-11) |
| Input validation | The site has no form or user input, so there is nothing to validate |
| Secret handling | No passwords, keys or hosting credentials are stored in the repository or documents; hosting and GitHub passwords are not shared |
| Authentication | None; `has_auth` is false, so no login threat model is needed |
| Graceful failure | Reading and saving the language use try/catch, so the site still works if browser storage is blocked (T-16 still to run) |
| Backup of source files | Source is in the public GitHub repository, in the Bolt project and on the hosting account |
| Privacy | No phone number, address, grades, documents or photos; no visitor data collected |