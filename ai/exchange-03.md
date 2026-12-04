---
id: 3
date: 2026-12-05
tool: OpenAI Codex
model: GPT-6 (Codex, variant not shown)
stage: testing
---

## Prompt summary

Execute a test matrix tied to every acceptance criterion and record what can be verified locally.

## Exact prompt

Prepare and execute TSIS #01 browser testing for /workspace/tsis01-StudentID. Own only docs/04_testing.md, docs/tests.csv, docs/evidence browser-visible captures and any scratch test scripts outside repo. Use course guide in /workspace/attachments, requirement IDs from design agent (coordinate), and check at least 12 executed scenarios including all acceptance criteria, Chromium/full locales on mobile 375px and desktop, keyboard and accessibility, graceful failure, validation or absence of form as scope calls for, links/assets, privacy/network requests, and a second browser if available. Run on available local server, distinguish preview from InfinityFree deployment. User and other-person manual walkthrough is pending, teacher checkpoints are pending; do not turn browser automation or AI into a person's walkthrough. No invented tests or dates. See /usr/bin/chromium and Python playwright; inspect existing cross-browser binaries first. Work on harness now; await notification of finalized src before final execution. Your eventual complete response will be used in actual testing exchange evidence. Keep evidence few meaningful captures plus concise results, no sensitive data. Do not edit source or git.

## Complete response

Ran 22 checks against the final personalized site. All 21 local checks passed. The public InfinityFree check remains blocked because the site was kept local as requested.

Chromium and Firefox passed the Kazakh, Russian and English checks at desktop and mobile widths. The Education heading stayed visible when switching languages, with the URL fragment and keyboard focus preserved. Missing, incomplete and blank translation catalogs each fell back to English without script errors. Axe-core found zero violations across 27 applicable rules. The student ID and group were absent from the website source.

The [testing report](/workspace/tsis01-StudentID/docs/04_testing.md), [traceability table](/workspace/tsis01-StudentID/docs/tests.csv), [browser log](/workspace/tsis01-StudentID/docs/evidence/browser-results.txt) and [reproducible runner](/workspace/tsis01-StudentID/docs/evidence/browser-checks.py) are ready to package. A second person’s manual walkthrough remains pending.

## Output used

The test matrix, screenshots, automation script and raw evidence were included in the assignment package.

## Problems found

An initial test wrongly required a Kazakh-specific character in the localized title itself. The heading and title can retain the same student name, and the localized brand does not necessarily use a letter specific to Kazakh. The public InfinityFree check remains blocked because no public host URL was available. The student requested to handle their own submission.

## Changes made

Checked localized titles for their known correct values and verified Kazakh-specific characters in other localized content. Reran the matrix after the student-approved identity, fallback and sticky-header changes.

## Verification sources

docs/04_testing.md, docs/tests.csv, docs/evidence/browser-results.txt, docs/evidence/browser-checks.py and the three browser captures.
