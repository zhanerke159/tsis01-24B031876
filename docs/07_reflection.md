# Reflection

## From the first prompt to launch
I began with one detailed prompt to Bolt: a static site in plain HTML, CSS and JavaScript, three languages, eight sections and the data attributes required for automated checks. Bolt produced three files that worked at once, but the first version was not ready to publish. It still carried Vite starter files, social-preview tags pointing to Bolt's server, a typo and unnatural phrases in the Kazakh text, and a Russian heading that did not match the menu. A second prompt fixed these and improved the design with a hero, chips, cards, current-section highlighting and reduced-motion support. The site then went into a public GitHub repository built from the course template and onto InfinityFree at https://24b031876.freedev.app.

## What I verified
I ran an automated browser check on the code: switching between Kazakh, Russian and English changes the page language and title, the chosen language is remembered after a reload, there is no horizontal scrolling at 375 px, all eight sections are present, no image lacks alt text, and every external link uses HTTPS. I opened the deployed site on a desktop and confirmed the Kazakh letters display correctly. One friend opened it on an iPhone in Safari and told me everything works. I also reviewed the Bolt code and decided which suggestions to apply; the reasons are in the AI review document.

## Difficulties and how I handled them
Several problems were not about the website itself. Uploading the template through the GitHub page lost the folders, and my first Git commit was made in the wrong directory, so I had to copy the folders into the cloned repository and commit again. Bolt's first publish failed because the site files sat in a `src` folder; Bolt moved them to the project root and the second publish worked, while the repository keeps `src` as the course requires. The new InfinityFree domain did not open for several minutes. The updated Submission Guide also showed that an earlier answer from my AI assistant was wrong: my group is written as "Tue, 13 - 16", and `submission.json` must be committed before the tag.

## What I learned about working with AI
The AI saved time on structure and wording, but its output needed checking. Generated text can sound more impressive than the facts, so I kept achievements as "none listed yet" and left out the previous school. Descriptions of my projects were written by Bolt from their names, and I have to confirm that they are true. I recorded the real prompts and responses in the `ai` folder, including the mistakes.

## Remaining limitations
The site did not open on my mobile internet although it works on Wi-Fi, and I do not yet know why. Some tests are still open, among them RU and EN on the hosted site, other browsers and the keyboard check. My automated check ran on files rebuilt from pasted text, so the 375 px result must be repeated on a real phone. Content below the first screen appears only after scrolling because of the reveal animation. The site is one page with no photos, no achievements yet and a single contact link.

## Next improvement
First, find out why the site does not open on mobile internet and finish the open tests. Next, check the project descriptions against my repositories and replace anything inaccurate. After that, add real achievements and project details when I am ready to publish them, and decide whether the reveal animation is worth keeping.