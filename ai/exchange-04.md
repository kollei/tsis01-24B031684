---
id: 4
date: 2026-12-05
tool: OpenAI Codex
model: GPT-6 (Codex, variant not shown)
stage: debugging
---

## Prompt summary

Reproduce translation loading failure against the first output and validate a fallback.

## Exact prompt

New, real debugging exchange for TSIS evidencing. Work read-only on /workspace/tsis01-StudentID/src and use the local page http://127.0.0.1:3000/ with automated Playwright or inspect sources. Reproduce how the first implementation handles missing content.js and compare English fallback, disabled JavaScript, and reliable locale selector behavior. Check for an actual defect and propose the smallest robust fix with verification steps. Send the complete final response with findings, exact reproduction and evidence, and no edits. I am independently styling soon, so use /workspace/tsis01-StudentID/docs/evidence/first-output/ as the original if latest src changes.

## Complete response

The first implementation leaves the language buttons enabled when switching is unavailable. I reproduced both failure modes in Playwright with Chromium 156.0.8078.79 at `http://127.0.0.1:3000/`.

| Scenario | Observed |
| --- | --- |
| Normal load | Clicking Kazakh, Russian and English updated `<html lang>`, the title, the heading and the active button. No page errors. |
| `content.js` blocked with `page.route('**/content.js', lambda route: route.abort())` | All eight English sections and the Education anchor worked. Each language click raised `ReferenceError: fieldNotesContent is not defined`. |
| JavaScript disabled with `browser.new_page(java_script_enabled=False)` | The English page and Education anchor worked. The enabled language buttons did nothing. |

Mark the selector group `hidden` in the HTML and add `.languages[hidden] { display: none; }` because the existing stylesheet applies `display: flex` to the group. In `app.js`, check `typeof fieldNotesContent !== 'undefined'`, attach the handlers, then reveal the selector.

I tested that patch in memory against the saved first output. All three scenarios passed. The normal load retained the three language choices, both fallback cases kept the English content and anchor navigation, and no page errors were reported. No project files were edited.

## Output used

Reproduced the missing-script error and adopted progressive enhancement for the selector.

## Problems found

The baseline enabled controls without verifying that translations had loaded.

## Changes made

Hide the selector until initialization succeeds, validate all required translations and show an English fallback status if switching is unavailable.

## Verification sources

src/index.html, src/app.js, src/styles.css and the fault injection results in docs/evidence/browser-results.txt.
