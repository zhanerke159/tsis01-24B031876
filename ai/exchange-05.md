---
id: 5
date: 2026-12-05
tool: Claude (claude.ai)
model: Claude Sonnet 5.5
stage: testing
---
## Prompt summary
Asked Claude to check my site files against the requirements. Claude ran an automated browser check (Playwright, Chromium) and wrote tests.csv.

## Exact prompt
My message: the three file contents (index.html, script.js, style.css) pasted into the chat, after "проверь" and the repository link.

## Complete response
(Claude also ran the browser check in the sandbox; the output is in docs/evidence/automated_check_output_2026-12-06.json. The chat message that reported the result:)

Я проверил присланный код и сделал `tests.csv`. В нём 18 тестов, все 9 критериев AC покрыты. Девять тестов я реально прогнал, остальные девять оставил пустыми, потому что их можете выполнить только вы.

**Что я проверил и как**
Вы прислали текст трёх файлов, а не файлы. Я пересобрал их из этого текста и запустил Playwright (Chromium). `script.js` и логика переключения языка воспроизведены полностью. В `index.html` я опустил декоративные SVG-иконки, а `style.css` записал сжато и без hover/transition-правил. Поэтому результаты показывают поведение кода, но не точный вид страницы. Проверку 375 px обязательно повторите на настоящем телефоне.

**Результаты (локально, 2026-12-05): всё прошло**
- Переключение KK, RU, EN меняет `<html lang>`, заголовок и текст, пустых блоков нет, нажатая кнопка помечается `aria-pressed`.
- Язык запоминается после перезагрузки.
- Горизонтального скролла на 375 px и 1280 px нет, ошибок в консоли нет.
- 8 секций `data-section` на месте, изображений без alt нет.
- Внешних ссылок три, все на `github.com` по https, строки `http://` в странице нет.

**Что видно при чтении кода**
- В версии нет `og:image` и `twitter:*`, и все правки казахского и русского текста применены.
- Вопросы остаются по описаниям проектов: «учебный проект по веб-разработке» вы должны подтвердить сами.
- Пункт меню «Хобби» и заголовок «Хобби и достижения» называются немного по-разному, но это мелочь.

## Output used
The test list (18 tests, every AC covered), the check script and its output (docs/evidence/automated_check.py and automated_check_output_2026-12-06.json); 9 tests marked PASS.

## Problems found
GitHub did not allow automated access to my repository pages, so Claude first rebuilt the files from the text I pasted into the chat (simplified, so only behaviour could be judged). Later I uploaded the repository archive and Claude repeated the same automated check on the real files of `src/`; the result was the same and is the one saved in `docs/evidence/`.

## Changes made
Tests that need a real phone or other people stay open in tests.csv until I run them; T-17 was done with a friend (iPhone, Safari).

## Verification sources
automated_check_output_2026-12-06.json; my own opening of the site on desktop (screenshot) and a friend's test on iPhone Safari.