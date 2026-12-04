# T1 · Requirements baseline and Agile plan

## Audience and goals

Field Notes is a personal academic portfolio for the KBTU course instructor, classmates, and visitors interested in the student's learning. A visitor should be able to understand the academic context, inspect an example of the work, and find the available contact information in Kazakh, Russian, or English on their own device. The student should be able to review and change public content without changing the page structure.

## Scope

One responsive, publicly readable portfolio page covers the introduction, education, selected subjects, activities and achievements, project evidence, plans, contact, and privacy. It uses in-page navigation, local assets, and display-language controls. English is the initial language. Kazakh and Russian have the same section structure and metadata. The student approved the public display name Balapash Aslan, the Computer Science major at KBTU and previous School No. 67. The student chose to omit additional profile details and public contact information. The page uses available course or project evidence for the learning, activity and plans areas and states that a public contact channel is unavailable.

The release target is an InfinityFree free subdomain served over HTTPS. The local preview supports development and testing. The course submission also requires the named public GitHub repository, populated `submission.json`, a `v1.0` release and the Microsoft Forms response. The release gates are tracked in [Deployment](06_deployment.md) and [Checkpoints](08_checkpoints.md).

Authentication, forms, analytics, a database, grades, personal documents, private photographs and third-party profile data are outside the implementation scope. Persistent language storage, translations beyond the three required languages and a custom domain are outside the baseline.

## Principal risks

| Risk | Impact | Response |
| --- | --- | --- |
| Some personal details are omitted by the student's choice | The site cannot provide a public contact channel or a full account of extracurricular activities and career plans | Publish the approved profile facts and use verifiable course or project context elsewhere. Record those limitations for the submission. |
| Translations drift as copy changes | Visitors miss information or misunderstand the controls | Use a shared structure and consistent content keys. Check all three languages, section links, language attributes and metadata after copy changes. |
| Long labels and narrow screens | Navigation or language options become inaccessible | Use wrapping layouts, avoid fixed content widths and verify all three languages at 375 px. |
| Sensitive content enters public source | The content remains retrievable from Git history | Review the staged source, documents, images and history before publication. Keep account credentials and sensitive information out of the workspace deliverables. |
| Host or account setup is delayed | Hosted checks and release evidence are pending | Keep a runnable static source tree, test locally, then repeat the browser matrix at the actual InfinityFree URL. |
| Automated tests miss a usability issue | A visitor can be blocked despite passing checks | Exercise keyboard-only navigation and invite another person to complete concrete tasks independently. |

## Requirements register

The [requirements register](requirements.csv) is the working list for functional and non-functional requirements, user stories and Given / When / Then acceptance criteria. The [test register](tests.csv) records actual observations and evidence.

| Acceptance criterion | Behavior | Requirements |
| --- | --- | --- |
| AC-01 | Select Kazakh and read localized content and metadata | FR-01, NFR-02 |
| AC-02 | Select Russian and read localized content and metadata | FR-01, NFR-02 |
| AC-03 | Read the default English page and return to English after switching | FR-01, NFR-02 |
| AC-04 | Use named-section navigation and find project evidence | FR-04, FR-06, FR-10, NFR-02 |
| AC-05 | Read and operate the site at 375 px | FR-01, NFR-01 |
| AC-06 | Navigate and change language with the keyboard | FR-10, NFR-02 |
| AC-07 | Read only verified or explicitly limited profile content | FR-03, FR-04, FR-05, FR-07, NFR-03 |
| AC-08 | Find contact and privacy details with safe behavior | FR-08, FR-09, NFR-03, NFR-04 |
| AC-09 | Open the release on InfinityFree over HTTPS across browsers and verify its resources | FR-01, FR-10, NFR-04, NFR-05, NFR-08 |
| AC-10 | Read the English page and navigate with JavaScript unavailable | FR-11, NFR-06 |
| AC-11 | Keep a visitor's section while the language changes | FR-02, NFR-02 |
| AC-12 | Trace and maintain the localized site and public release | FR-12, NFR-07 |

## Prioritized backlog

| Priority | Iteration | Work | Evidence |
| --- | --- | --- | --- |
| High | 1 | Establish scope, content inventory, stories and success criteria | Requirements register and privacy review |
| High | 1 | Design sitemap, wireframes, language interaction and component boundaries | Editable diagrams and [Design](03_design.md) |
| High | 1 | Build the first usable HTML/CSS/JS prototype with all eight sections and three languages | Initial prompt, prototype snapshot and source |
| High | 1 | Verify anchors, translation, metadata, keyboard navigation and narrow layouts | Early browser results |
| High | 1 | Confirm public profile details and contact preference with the student | Approved education details and chosen omission of public contact |
| High | 2 | Review security, content omissions, dependencies, cross-browser behavior and fallback | Review disposition, fixes and test results |
| High | 2 | Run a task-based session with another person and record their observations | Manual session and any resulting changes |
| High | 2 | Upload to InfinityFree and validate the public HTTPS site on desktop and mobile | Hosted test evidence and launch record |
| High | 2 | Build the report, AI evidence and presentation. Record the release tag and final SHA for submission | Submission bundle and tagged repository |

Iteration 1 produces a working prototype from the requirements and design. Iteration 2 verifies and prepares the same product for release. The five teacher supervision checkpoints span these iterations. [Checkpoints](08_checkpoints.md) records their actual status and any changes resulting from feedback.
