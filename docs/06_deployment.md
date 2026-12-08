# Deployment and launch

## Published site

The student uploaded the contents of `src/` to `htdocs` for the InfinityFree subdomain. The source includes `index.html`, `styles.css`, `content.js`, `app.js` and the original WebP illustration. The site now opens over HTTPS. [Field Notes](https://aslan.xo.je/)

The initial deployment record describes `v1.0`. The later activities update was verified on the public site on 8 December. The cache fix requires uploading the revised `content.js` and `index.html` to the same `htdocs` directory. The new page includes the dictionary version in the script URL. When changing the dictionary again, update its version in `index.html` so browsers request the matching copy. [Cache test evidence](evidence/language-cache-check.txt)

| Release item | Status |
| --- | --- |
| Public InfinityFree URL | `https://aslan.xo.je/`. Verified in Chromium and Firefox. |
| Public GitHub repository | [`kollei/tsis01-24B031684`](https://github.com/kollei/tsis01-24B031684). |
| Final release tag and commit | [`v1.0`](https://github.com/kollei/tsis01-24B031684/tree/v1.0) identifies the submitted source and evidence. Use `git rev-parse v1.0` after cloning to obtain its full commit SHA. |
| Launch date | 6 December 2026 (UTC+5). |
| Screenshots | [Public desktop](evidence/hosted-desktop-en.png) and [public mobile](evidence/hosted-mobile-kk.png). |
| Account and authentication | The website uses no sign-in, forms, secrets or server-side code. |
| Form | Managed by the student. The coursework package was prepared for the student's own submission. |

## Server checks and limitations

The preflight initially reached InfinityFree's default welcome page. After upload, Chromium and Firefox loaded the Field Notes page and its assets over HTTPS with certificate verification enabled. T-09 exercised all languages on desktop and at 375 px. InfinityFree presents a JavaScript browser check on a fresh session. The English HTML and native section links worked with JavaScript disabled after the browser check. [Hosted verification evidence](evidence/hosted-results.txt)

## Repository release

The tagged release preserves the project history, the launch evidence and the submitter metadata. The public repository provides the commit SHA for the student's own submission. [Tagged source](https://github.com/kollei/tsis01-24B031684/tree/v1.0)
