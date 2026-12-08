# Testing, security and quality

## Execution scope

On 6 December 2026 (UTC+5), the site was served from `src/` through a loopback Python HTTP server. Playwright drove Chromium 156.0.8078.79 and Firefox 153.0. Both engines exercised Kazakh, Russian and English at 1440 CSS pixels and 375 CSS pixels. The 375-pixel Chromium checks measured the document width and inspected headings for clipping. Each locale check covered the eight required content sections, navigation, page title, description and root language. T-04 tested internal navigation in Chromium and checked the two external HTTPS responses separately through the environment's standard HTTP client.

The [test register](tests.csv) records actual and expected outcomes, run date and evidence. All twelve acceptance criteria have a matching entry. Twenty-one local checks passed. T-09 passed on InfinityFree on 6 December, after the student uploaded the site and the public page replaced the default welcome screen. The hosted check covered the three languages and all eight sections in Chromium and Firefox at desktop and 375 px widths. [Hosted evidence](evidence/hosted-results.txt)

## Activity update after v1.0

On 6 December, Chromium and Firefox locally displayed the approved activities in all three languages at 1440 px and 375 px. The page fit both widths, contained all eight sections, and showed the new activities in English when JavaScript was disabled. The tagged `v1.0` site is the version represented by T-09 and the hosted screenshots. On 8 December a clean Chromium session loaded the revised activities on InfinityFree in all three languages at both widths.

## Manual mobile check

The student reported that another person used the site in Chrome on a phone on 5 December and encountered no issues. T-23 records the reported result and its scope. The device model, exact link and individual actions were not recorded. [Manual test record](evidence/manual-mobile-check.md)

## Cached translations

On 8 December, both unpatched combinations of older HTML and newer translations, or newer HTML and older translations, reproduced the English fallback warning. The corrected HTML requests `content.js?v=2`. The updated translation dictionary also supplies the activity key used by cached `v1.0` HTML. T-24 verified both cases in Chromium and Firefox at 1440 px and 375 px. The cache fix awaits upload to InfinityFree. [Cache test evidence](evidence/language-cache-check.txt)

| Evidence | What it records |
| --- | --- |
| [Browser results](evidence/browser-results.txt) | Outcome and observation for every test, including the launch gap. |
| [English desktop](evidence/desktop-en.png) | Desktop home page and language controls after loading the local site. |
| [Kazakh mobile](evidence/mobile-kk.png) | Kazakh text and language controls at 375 CSS pixels. |
| [Russian mobile](evidence/mobile-ru-projects.png) | Russian project section at 375 CSS pixels. |
| [Public English desktop](evidence/hosted-desktop-en.png) | English home page loaded from InfinityFree in Chromium at 1440 CSS pixels. |
| [Public Kazakh mobile](evidence/hosted-mobile-kk.png) | Kazakh home page loaded from InfinityFree in Chromium at 375 CSS pixels. |

## Accessibility and usability

T-06 used keyboard events to tab to the visible skip link, move focus to the main landmark, then tab to the Kazakh button and activate it. The selected language updated the root language and the button's programmatic pressed state. At 375 pixels, the tab order followed the visual layout from the brand to the three language controls and then to the navigation row. T-14 ran axe-core 4.11.1 checks tagged WCAG 2.0 or 2.1 A and AA against the desktop English page. T-23 records the separate mobile check reported by the student.

## Defect and correction

In the preserved first output, blocking `content.js` while leaving `app.js` enabled made the visible language controls throw a reference error when activated. The revised page shows the default English fallback until the script verifies the catalog and required translation keys. T-18 retested a missing catalog. T-20 simulated a catalog missing one required key. T-22 tested a required value containing only whitespace. The selector stayed hidden, the English page and section links still worked, and the browser reported no script error in all three cases. T-10 and T-16 also covered disabled JavaScript and blocked script requests. At 1440×800, switching from Kazakh to Russian could move the Education heading behind the sticky header. The final switcher scrolls the current target back into view when a translation moves it out of view. T-21 confirmed the heading stayed below the header with the URL fragment and Russian button focus preserved.

## Security and dependability

T-13 captured requests and response statuses for the local page, styles, scripts and original illustration. All were first-party resources. It checked character encoding, viewport metadata and the image's explicit empty alternative text for the decorative illustration. T-08 compared the contact links with the approved Telegram and GitHub destinations in all three languages and in the English fallback. T-08 and T-19 verified there were no forms, cookies, browser storage entries or IndexedDB writes in the local application. Opening one of the contact links takes the visitor to the external service. The site has no application authentication, user input, API keys or other service credentials. The public HTML, CSS and JavaScript matched the source. The WebP loaded over HTTPS and decoded at its intended size. T-09 validated HTTPS with certificate checks enabled. InfinityFree uses its own initial JavaScript browser check. The native English fallback worked with application scripts disabled after that host check. [Hosted evidence](evidence/hosted-results.txt)

## Reproducing the browser checks

The [Playwright runner](evidence/browser-checks.py) requires Python 3.10 or later, Playwright 1.62.0 with Chromium and Firefox, and axe-core 4.11.1. The tools can be installed outside the project. From the project root, provide the path to the installed `axe.min.js`.

```sh
python docs/evidence/browser-checks.py --axe-core /path/to/axe-core/axe.min.js --quick
```

The runner starts its own loopback server. Omit `--quick` to regenerate the automated entries in the register, log and screenshots. The independently recorded mobile and cache checks remain in the register. Use `--chromium` with an executable path for an installed system Chromium. The final evidence used system Chromium and the Playwright Firefox download.
