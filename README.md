# Field Notes — TSIS #01

Field Notes is a KBTU software engineering course portfolio. It presents the website project and its engineering evidence in Kazakh, Russian, and English. This local draft uses course and project facts that can be verified. The student profile and publication details are pending confirmation.

## Run locally

From the repository root run:

```sh
python3 -m http.server 3000 --directory src
```

Open `http://localhost:3000/` in a browser. No build, package installation, database, or login is required. For an InfinityFree release, upload the contents of `src/` into the site’s `htdocs/` directory and check the public HTTPS URL.

## Repository map

| Path | Contents |
| --- | --- |
| `src/` | Static site, translations, styling, and original artwork |
| `docs/` | Requirements, content review, design, testing, review, deployment, and reflection |
| `docs/diagrams/` | Editable sitemap, wireframes, and UML |
| `docs/evidence/` | Initial implementation prompt, first prototype, and test evidence |
| `ai/` | AI prompts, complete recorded responses, and evaluations |
| `submission/` | Report, source links, AI evidence, demo details, and presentation |
| `submission.json` | Submission metadata. The final release requires student and publication details. |
| `LICENSES.md` | Asset provenance and development tools |

## Acceptance criteria

Keep all eight content sections and all three language buttons discoverable. Switching language updates the content, accessible labels, document language, title, and description while retaining the current section. The English fallback, anchor navigation, keyboard controls, and 375 px layout are checked locally. The launch also requires verification on the InfinityFree HTTPS site.

## Release status

The public GitHub repository, InfinityFree deployment, `v1.0` release, and Microsoft Forms response remain pending. See [deployment notes](docs/06_deployment.md) for the release sequence and [testing notes](docs/04_testing.md) for observed results.
