# Deployment and launch

## Local release candidate

The static release is ready in `src/`. It contains `index.html`, `styles.css`, `content.js`, `app.js` and the original WebP illustration. The separate upload archive contains the same five files with `index.html` at the archive root. The local server returns HTTP 200 for the entry page and illustration. Desktop and mobile screenshots and the browser test observations are in `docs/evidence/`.

| Release item | Status |
| --- | --- |
| Public InfinityFree URL | The student provisioned `https://aslan.xo.je/`. Field Notes is awaiting upload to the domain's `htdocs/` directory. |
| Public GitHub repository | Pending. Local `main` has meaningful Git commits and can be transferred to a repository named `tsis01-24B031684`. |
| Final release tag and commit | Reserve `v1.0` for the verified public release with complete URLs. Resolve its full 40-character commit SHA with `git rev-parse v1.0` after tagging. |
| Launch date | Pending public deployment. |
| Screenshots | Local browser evidence is included. Add InfinityFree screenshots after hosted verification. |
| Account and authentication | The website uses no sign-in, forms, secrets or server-side code. |
| Form | Managed by the student. The coursework package was prepared for the student's own submission. |

## Hosting preflight

On 6 December 2026, Chromium 156.0.8078.79 reached the InfinityFree welcome page at the assigned subdomain over HTTPS with certificate verification enabled. After the provider's browser check, the server returned HTTP 200. The heading read “Your domain is ready!” and the page contained none of the portfolio sections. The hosted test requires the upload archive to be extracted so that `index.html` is directly in the domain's `htdocs/` directory.

## Release sequence

1. [Register with InfinityFree](https://dash.infinityfree.com/register) and create a free subdomain. In File Manager or FTP upload the contents of `src/` directly to the site's `htdocs/`. If using the upload archive, extract its contents there. The resulting entry point is `htdocs/index.html`. Confirm the public site serves a valid HTTPS certificate.
2. Test the deployed URL with Chromium and Firefox and at desktop and 375 px sizes. Switch to Kazakh, Russian and English, follow all shared navigation, load the original artwork, and exercise keyboard focus and the English fallback. Verify the correct Unicode copy, selected state and metadata. Record the date, URL, results and any limitations.
3. Create an empty public GitHub repository named `tsis01-24B031684` and connect the local Git history to it. The delivery includes a Git bundle which can be cloned to preserve the existing commits. Fill in the actual site and repository URLs in `submission.json`, `02_Source.txt` and `04_Demo.txt`. Add the hosted evidence and launch date, then rebuild the report and presentation from the verified sources.
4. Commit the release metadata and evidence. Tag that commit `v1.0`, push the branch and tag, and capture the full SHA for the student’s submission.
