---
id: 6
date: 2026-12-05
tool: OpenAI Codex
model: GPT-6 (Codex, variant not shown)
stage: review
---

## Prompt summary

Request an independent review and verify findings beyond the initial successful paths.

## Exact prompt

Independent agentic code review exchange for TSIS #01. Read-only review current final candidate /workspace/tsis01-StudentID/src and design/requirements, using live local http://127.0.0.1:3000/ via Playwright if useful. Review against requirements, accessibility, keyboard and 375px, privacy/security, and maintainability. Send precise candidate changes with evidence, references and trade-offs. Flag tasks blocked by student access/person review. Evaluate whether saving locale preferences across visits is useful versus page-only given privacy, and whether focus/anchor needs real change. This will serve as a real documented review. No edits or git operations.

## Complete response

I reviewed the portfolio source and exercised the local site in Chromium. The site rendered the approved name, KBTU major and previous school in all three languages. Each language updated the document title, description, root language and selected-button state. At 375 CSS pixels, all three versions fit without horizontal scrolling. Axe reported zero violations in each language. The page requested only its own HTML, CSS, two scripts and WebP image. [Website source](/workspace/tsis01-StudentID/src/index.html)

- **Keep the anchor visibility fix.** At 1440 × 800, switching from Kazakh to Russian at `#education` previously moved the heading from 50.3 px below the sticky header to 52.6 px behind it. On the updated candidate, the heading stayed about 50 px below the header, the fragment stayed `#education`, and focus remained on the Russian button. The conditional scroll keeps the section visible without redirecting keyboard focus. [Language controller](/workspace/tsis01-StudentID/src/app.js:11)
- **Keep the English fallback and blank-string validation.** With the dictionary request blocked, the page displayed its English content and fallback message. After inserting a whitespace-only Russian heading into the local test response, I confirmed the invalid dictionary left the English fallback available and the language controls hidden. The decorative illustration’s empty `alt` is appropriate because it conveys no content. [Language initialization](/workspace/tsis01-StudentID/src/app.js:39) · [Decorative illustration](/workspace/tsis01-StudentID/src/index.html:43)
- **Leave keyboard order as it is for this release.** At 375 px, focus moves from the top-row brand through the second-row navigation and back to the top-row language controls. The groups remain coherent, all controls are reachable, focus is visible, and the skip link moves focus to `#main`. A future layout revision could align visual and DOM order at both breakpoints. The observed behavior does not justify custom tab indices or programmatic focus changes. [Header markup](/workspace/tsis01-StudentID/src/index.html:13) · [Responsive header CSS](/workspace/tsis01-StudentID/src/styles.css:353)
- **Keep the language choice page-only.** Remembering it would save repeat visitors a selection, but would add persistent state and change the documented English default. I confirmed empty cookie and storage state and that reload returns to English. [Language design](/workspace/tsis01-StudentID/docs/03_design.md)

The student chose to omit public contact and additional personal details. InfinityFree deployment checks, testing with another person, and teacher supervision still require evidence. The local Chromium and axe results cover the implementation under review.

## Output used

The independent reproduction established the sticky-header regression. The review also checked the approved profile, language state, local requests and keyboard reachability.

## Problems found

The layout could conceal the anchored heading despite retaining the fragment. The mobile visual grouping differs from keyboard order, though the controls were reachable and visible.

## Changes made

Reposition a formerly visible fragment when the translation moves it behind the sticky header or below the viewport. Preserve focus and avoid persistent storage.

## Verification sources

docs/05_ai_review.md, src/app.js, docs/tests.csv and docs/evidence/browser-results.txt.
