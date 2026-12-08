# Field Notes — TSIS #01

Field Notes is Balapash Aslan’s KBTU software engineering course portfolio. It presents selected coursework, an education profile and an interest in DevOps in Kazakh, Russian, and English.

## Run locally

From the repository root run:

```sh
python3 -m http.server 3000 --directory src
```

Open `http://localhost:3000/` in a browser. No build, package installation, database, or login is required. For an InfinityFree release, upload the contents of `src/` into the site’s `htdocs/` directory and check the public HTTPS URL.

## Demonstrate the site

1. Open Education and select Kazakh, Russian, and English. The section stays in view and the browser title changes.
2. Set the browser width to 375 px and Tab through the page. Use the skip link, then demonstrate the header links and language buttons with the keyboard.
3. Open Project and explain the four source files. `index.html` contains the sections and initial English copy. `styles.css` controls the layout. `content.js` holds the translations and `app.js` applies them.

The first version and implementation prompt are in `docs/evidence/`. `docs/tests.csv` connects acceptance criteria to observed results. T-21 checks section visibility and focus during a language switch.

## Repository map

| Path | Contents |
| --- | --- |
| `src/` | Static site, translations, styling, and original artwork |
| `docs/` | Requirements, content review, design, testing, review, deployment, and reflection |
| `docs/diagrams/` | Editable sitemap, wireframes, and UML |
| `docs/evidence/` | Initial implementation prompt, first prototype, and test evidence |
| `ai/` | AI prompts, complete recorded responses, and evaluations |
| `submission/` | Report, source links, AI evidence, demo details, and presentation |
| `submission.json` | Student and assignment metadata, including the public website and repository URLs |
| `LICENSES.md` | Asset provenance and development tools |

## Acceptance criteria

Keep all eight content sections and all three language buttons discoverable. Switching language updates the content, accessible labels, document language, title, and description while retaining the current section. The English fallback, anchor navigation, keyboard controls, and 375 px layout are checked locally. The launch also requires verification on the InfinityFree HTTPS site.

## Release status

Field Notes is published on InfinityFree. The original submission is tagged `v1.0`. The `main` branch carries the later mobile test record and the translation cache fix. [GitHub release tag](https://github.com/kollei/tsis01-24B031684/tree/v1.0) · [Public website](https://aslan.xo.je/) · [Deployment notes](docs/06_deployment.md) · [Test results](docs/04_testing.md)
