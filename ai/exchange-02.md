---
id: 2
date: 2026-12-05
tool: OpenAI Codex
model: GPT-6 (Codex, variant not shown)
stage: implementation
---

## Prompt summary

Generate a runnable baseline from the requirements and preserve its original source.

## Exact prompt

Build the first usable website prototype for TSIS #01 in /workspace/tsis01-StudentID/src/ using semantic static HTML, CSS and vanilla JS. Work only on src/ and when prototype passes quick smoke copy those exact files to docs/evidence/first-output/ (avoid .gitkeep). This message is the exact initial implementation prompt for assignment evidence. Context: KBTU software engineering assignment; follow the approved working baseline relayed by design agent. Single English-default, UTF-8 'Field Notes' personal portfolio starter, fixed in-page ids and required data-section markers intro, education, subjects, activities, projects, plans, contact, privacy. Always-visible keyboard-usable buttons data-testid lang-kk/lang-ru/lang-en with indicated current state, update html lang, title, description, all copy/nav/controls, preserve current hash section. Language labels in their own languages. Include skip link, focus states, no horizontal overflow at 375px, semantic landmarks/headings, no form, no authentication, no analytics, no database, no third-party dependencies. Put translation data in a logically separate file with honest KBTU course/TSIS context, and actual project artifact as evidence. User's preferred name, major, school, completed subjects, hobbies, achievements, plans and public contact are pending. Avoid making claims on their behalf, omit or describe unavailable personal details gracefully, use real project learning topics. Work iteratively: simple clean first version then snapshot exactly that initial output; I will substantially improve the design later. Send me your complete response for real AI evidence, describe files/API so I can safely design the final version. Do not touch git and stop writing src ASAP after your first usable output so I can polish.

## Complete response

Built the first usable Field Notes prototype and preserved its four files byte-for-byte in `/workspace/tsis01-StudentID/docs/evidence/first-output/`.

- `index.html` contains all eight required sections, an English fallback, in-page navigation, a keyboard skip link and the three always-visible language buttons.
- `content.js` holds the Kazakh, Russian and English copy and metadata. The content describes the KBTU assignment and the working site.
- `app.js` updates visible text, accessible labels, the page language, title, description and selected button while preserving the current section anchor. Language choice lasts for the current page.
- `styles.css` provides a responsive two-column layout that becomes single-column on narrow screens.

A Chromium smoke test over local HTTP at 375 px passed the eight section markers, keyboard skip link, project navigation, three language switches and titles, selected button state and anchor preservation. It found zero horizontal overflow or browser errors. Personal profile details and a public contact URL are pending.

## Output used

The English fallback, locale dictionary/controller split, semantic sections and fixed selectors became the implementation baseline.

## Problems found

The quick smoke test exercised successful loading. It did not exercise a blocked translation catalog or visually shifted sticky-header anchors.

## Changes made

Preserved the original four files, added the approved student profile, polished the visual design and strengthened language failure handling.

## Verification sources

docs/evidence/initial-prompt.md, docs/evidence/first-output/, and the matching snapshot in Git commit 7b824b7.
