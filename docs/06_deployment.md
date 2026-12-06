# Deployment and launch evidence

## Hosting
- Platform: InfinityFree free hosting with a free subdomain (no purchase).
- Public URL: https://24b031876.freedev.app (HTTPS)
- Launch date: 2026-12-05
- Final commit identifier: the commit tagged v1.0 (its full 40-character SHA is entered in the submission form; `submission/04_Demo.txt` names the tag)
- Release tag: v1.0

## Steps
1. Created an InfinityFree account and a hosting account with the free subdomain `24b031876.freedev.app`.
2. In File Manager opened `htdocs`, left the placeholder file and uploaded `index.html`, `style.css` and `script.js` (screenshot of the file list).
3. Opened the site: the first attempt at 13:51 failed with `ERR_CONNECTION_TIMED_OUT`; at 13:59 the site opened in Kazakh over HTTPS (new-domain DNS delay).
4. Additionally published a copy through Bolt: https://student-portfolio-we-oo83.bolt.host (the Bolt project page itself requires a Bolt login). The graded site is the InfinityFree one.

## Checks after upload
| Check | Result |
|---|---|
| Opens over HTTPS on desktop | Yes (T-13, screenshot) |
| Kazakh text and Cyrillic letters | Displayed correctly in KK |
| RU and EN on the hosted site | Top of the page displays correctly in both (T-14, screenshots of 2026-12-06 00:20) |
| Mobile layout | A friend tested on iPhone Safari and said everything works (T-17); real-phone 375 px check T-10 still open |
| Mobile internet | Did not open on my mobile internet while Wi-Fi worked; cause unknown, to be retested |
| Links and assets | Three external links over HTTPS; no local assets besides the three files |

## Screenshots (save in `docs/evidence/`)
`deployed_kk_desktop.png`, `file_manager.png`, `timeout_error_2026-12-05.png`, `bolt_published.png`, `tester_a_message.png`. The InfinityFree File Manager list (hide any credentials), the first timeout error, the Bolt publish message, and the phone test if the tester agrees.

## Hosting limitations
- The new subdomain needed several minutes before it opened; InfinityFree itself warns that DNS can take up to 72 hours.
- InfinityFree showed a notice that its control panel was unreachable at the time of setup.
- InfinityFree may add `?i=1` to the address on the first visit.
- The site did not open on my mobile internet during testing (open issue).
- Free hosting shows advertisements in the control panel; none are shown on the site.