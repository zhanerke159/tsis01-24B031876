# Supervision checkpoints

## How the checkpoints were handled
No separate live meetings were held. I asked the teacher whether the checkpoints are stages for him to review progress or meetings I must arrange. His written answer (given in the course chat while I was working on the project) was that I should fill this file with ideas, architectural solutions and thoughts that fit my situation, and that the checkpoints are for him to review. So each section below records what I prepared at that stage and my reasoning. **No teacher approval or feedback is claimed for any checkpoint.**

## 01 Requirements
- **Prepared:** `requirements.csv` (12 FR, 9 NFR, 7 US, 9 AC, two iterations) and `01_requirements.md` (audience, scope, exclusions, risks, backlog).
- **Decisions and thoughts:** keep the scope to one page because of free tokens and the deadline; publish only name, university, subjects, hobbies, project links and a GitHub contact; state "achievements: none listed yet" instead of inventing any; omit the previous school; no login or form, so no authentication threat model is needed.
- **Feedback:** none received.

## 02 Design
- **Prepared:** sitemap, desktop and mobile wireframes, sequence and component diagrams (Mermaid sources in `diagrams/`), `03_design.md`.
- **Decisions and thoughts:** D-01 one page with a client-side translations object; D-02 language kept in `localStorage`; D-03 system fonts and inline SVG, no libraries; D-04 scroll reveal with a reduced-motion switch-off. Trade-offs are in `03_design.md`.
- **Feedback:** none received.

## 03 Prototype
- **Prepared:** first version generated in Bolt from one detailed prompt (`docs/evidence/`), repository with the course structure, first review of the generated code.
- **Risks identified:** Bolt left Vite scaffold files (not shipped in `src/`), social-preview tags pointing to the platform's server (removed), and unnatural Kazakh and Russian wording (corrected); project descriptions written by Bolt had to be checked against my repositories.
- **Feedback:** none received.

## 04 Quality
- **Prepared:** `tests.csv` with 18 tests covering every acceptance criterion; automated checks (language switching, remembered language, no horizontal scrolling at 375 px, HTTPS links, alt text) with output in `docs/evidence/`.
- **Status:**  done: 12 of 18 tests run, 12 PASS, 0 FAIL; open: T-06, T-08, T-10, T-15, T-16, T-18. Manual test with another person done (T-17). Agentic review in 05_ai_review.md.
- **Feedback:** none received.

## 05 Launch
- **Prepared:** site uploaded to InfinityFree `htdocs` and opened over HTTPS at https://24b031876.freedev.app on 2026-12-05. The first attempt at 13:51 gave `ERR_CONNECTION_TIMED_OUT`; the site opened at 13:59 (new-domain DNS delay).
- **Status:** site live at https://24b031876.freedev.app; tag v1.0 created; full SHA entered in the submission form; reflection, screenshots and presentation in the repository.
- **Feedback:** none received.