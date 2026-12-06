# AI workflow and agentic review

OpenAI Codex assisted with planning, implementation, testing, debugging, refactoring and independent review on 5 December 2026. Each exchange received its relevant repository paths, acceptance criteria, privacy constraints and evidence expectations. The six exchange records retain the exact initial request and the complete final answer, followed by the decisions made on that output. Follow-up instructions adapted the work after the student confirmed the publication scope and the final source was ready.

The first implementation request and its four-file output were saved in `docs/evidence/`. After the language failure and anchor issues were reproduced, the final implementation was checked independently in browsers. Only student-approved facts were introduced into the public portfolio.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Keep the selector hidden until the locale script registers working handlers. | accepted | The first output exposed buttons that generated errors when the catalog was blocked. Three complete locales render on a normal load and English remains usable on failure. | `src/index.html`, `src/app.js`, `src/styles.css`. T-10 and T-18. |
| R-02 | Reject strings containing only whitespace during locale initialization. | accepted | A type check alone let a blank Contact label pass, leaving a link without a useful name. | `src/app.js`. T-20 and T-22. |
| R-03 | Merge repeated CSS declarations for the same language button selector. | accepted | The common interaction styles belong together. Variant rules still express hover and selected states. | `src/styles.css`. T-06 and T-12. |
| R-04 | Disable the language buttons until translations are ready. | corrected | Progressive enhancement was retained. The final design hides unusable controls and shows a clear English status until initialization succeeds. | `src/index.html`, `src/app.js`. T-10 and T-18. |
| R-05 | Remember the selected language using storage between visits. | rejected | A repeat visitor would save a click. The design already promises a fresh English start and has no need to persist visitor state. | `docs/03_design.md`, `src/app.js`. T-03 and T-19. |
| R-06 | Restore the previously visible anchored heading if a translation moves it behind the sticky header. | accepted | Changing the locale can affect the whole page layout. Conditional scrolling preserves the reading position and leaves focus on the selected button. | `src/app.js`. T-21. |
| R-07 | Align mobile visual and focus order through the header layout. | accepted | The earlier layout moved keyboard focus down to navigation and back up to the language controls. The revised DOM and layout both place language controls before section links. | `src/index.html`, `src/styles.css`. T-06. |

The agent verified browser behavior and documented narrower observations on mobile focus order. Manual testing with a second person and teacher supervision remain outside these AI checks.
