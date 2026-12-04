# Deployment and launch

## Local release candidate

The static release is ready in `src/`. It contains `index.html`, `styles.css`, `content.js`, `app.js` and the original WebP illustration. The local server returns HTTP 200 for the entry page and illustration. Desktop and mobile screenshots and the browser test observations are in `docs/evidence/`.

| Release item | Status |
| --- | --- |
| Public InfinityFree URL | Pending. No hosting account or subdomain was supplied for this coursework package. |
| Public GitHub repository | Pending. Local `main` has meaningful Git commits and can be transferred to a repository named `tsis01-24B031684`. |
| Final release tag and commit | Reserve `v1.0` for the verified public release with complete URLs. Resolve its full 40-character commit SHA with `git rev-parse v1.0` after tagging. |
| Launch date | Pending public deployment. |
| Screenshots | Local browser evidence is included. Add InfinityFree screenshots after hosted verification. |
| Account and authentication | The website uses no sign-in, forms, secrets or server-side code. |
| Form | Managed by the student. The coursework package was prepared for the student's own submission. |

## Release sequence

1. Create the free InfinityFree hosting account and subdomain. Use the File Manager or FTP to upload the contents of `src/` directly to the site's `htdocs/`. Confirm the public site serves a valid HTTPS certificate.
2. Test the deployed URL with Chromium and Firefox and at desktop and 375 px sizes. Switch to Kazakh, Russian and English, follow all shared navigation, load the original artwork, and exercise keyboard focus and the English fallback. Verify the correct Unicode copy, selected state and metadata. Record the date, URL, results and any limitations.
3. Connect the local Git history to the public repository required by the guide. Fill in the actual site and repository URLs in `submission.json`, `02_Source.txt` and `04_Demo.txt`. Update the evidence and launch date, then rebuild the report and presentation from the verified sources.
4. Commit the release metadata and evidence. Tag that commit `v1.0`, push the branch and tag, and capture the full SHA for the student’s submission.
