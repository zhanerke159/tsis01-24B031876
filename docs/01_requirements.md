# T1 – Requirements baseline and Agile plan

Owner: Zhanerke Manapaly (24B031876). Group: Tue, 13 - 16.
Machine-readable requirements: [`requirements.csv`](requirements.csv).

## Audience and goals
- **Audience:** recruiters, KBTU instructors and classmates, and people the owner shares the link with.
- **Visitor goals:** quickly learn who the owner is, what she studies, what she has built and how to reach her, in Kazakh, Russian or English.
- **Owner goals:** a small honest personal site for the TSIS #01 assignment and a base for her future portfolio.

## Scope
A one-page static site (HTML, CSS, vanilla JavaScript) with sections: intro, education, subjects, activities, projects, plans, contact, privacy; three languages; desktop and mobile; hosted on InfinityFree over HTTPS.

## Constraints
Free hosting and free subdomain only; free tokens on the vibe-coding platform (Bolt); deadline 6 December 2026 23:59; no purchases; individual work.

## Exclusions (out of scope)
Login or any private area, contact form, database, blog, photos of the owner or other people, grades, phone number, home address, additional languages.

## Risks
| Risk | Mitigation |
|---|---|
| Oversharing personal data | Only owner-approved details; classification in `02_content_privacy.md` |
| Wrong or unnatural Kazakh/Russian text | Owner reads every translation; fixes tracked in `ai/` and `05_ai_review.md` |
| Invented claims in generated text | Review of every project and achievement statement |
| Free vibe-platform tokens run out | One detailed first prompt, then small targeted edits |
| Short time before deadline | Small scope, one page, no extra features |

## Prioritized backlog
| Rank | Items | Priority |
|---|---|---|
| 1 | FR-01, FR-02, FR-03, FR-04, FR-07, FR-09, FR-10, NFR-01 to NFR-04 | high |
| 2 | FR-05, FR-06, FR-08, NFR-05 to NFR-07 | medium |
| 3 | FR-11, FR-12, NFR-08, NFR-09 | iteration 2 |

User stories US-01 to US-07 and acceptance criteria AC-01 to AC-09 are in `requirements.csv` (Given / When / Then).

## Iterations
- **Iteration 1** (2026-12-03): baseline sections, language switching and privacy statement generated in Bolt from the first prompt (`docs/evidence/`).
- **Iteration 2** (2026-12-04): after my own review of the generated code: removed social-preview tags pointing to the platform's server, corrected Kazakh and Russian wording, added visual design, current-section highlight and reduced-motion handling (FR-11, FR-12, NFR-08, NFR-09).

## Changes after teacher checkpoints
No separate teacher checkpoint meetings were held, so no changes are recorded after a meeting. How the checkpoints were handled is described in `08_checkpoints.md`.