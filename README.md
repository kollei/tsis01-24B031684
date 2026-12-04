# Field Notes — TSIS #01

Field Notes is Balapash Aslan’s KBTU software engineering course portfolio. It presents the website project in Kazakh, Russian, and English and includes the approved education profile. Personal details beyond that profile are omitted at the student’s request.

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
| `submission.json` | Student and assignment metadata. Publication URLs remain pending. |
| `LICENSES.md` | Asset provenance and development tools |

## Acceptance criteria

Keep all eight content sections and all three language buttons discoverable. Switching language updates the content, accessible labels, document language, title, and description while retaining the current section. The English fallback, anchor navigation, keyboard controls, and 375 px layout are checked locally. The launch also requires verification on the InfinityFree HTTPS site.

## Release status

The local repository and site are prepared for owner-managed release. The public GitHub repository, InfinityFree deployment, and final `v1.0` tag require publication URLs and hosted verification. See [deployment notes](docs/06_deployment.md) for the release sequence and [testing notes](docs/04_testing.md) for observed results.
