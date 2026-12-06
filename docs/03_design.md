# T3 · Software design

## Architecture

Field Notes is a single static portfolio. The planned InfinityFree release uses the files in `src/` as its web root. The browser reads one semantic HTML document, applies the local stylesheet and runs a small JavaScript language controller with local dictionaries. The English document contains the core content and meaningful navigation on the initial load. The page uses no database, build step, runtime framework, visitor accounts, form endpoint, or external services to render its content.

The page structure has clearly defined responsibilities:

- `src/index.html` contains the document metadata, skip link, header, navigation, eight content sections and footer.
- Stable section IDs support direct links. The matching `data-section` values provide consistent check targets across all languages.
- `src/styles.css` provides visual hierarchy, flexible layout and visible focus. Narrow viewports stack or wrap controls and content in the document's reading order.
- `src/app.js` updates text and accessible labels, changes the root `lang` value, updates document metadata and exposes the current choice on the language controls.
- `src/content.js` provides equivalent titles, navigation labels and section copy keyed independently of the CSS styling.
- The contact and privacy areas offer student-approved HTTPS links to Telegram and GitHub and explain how the site handles data.

[Component diagram](diagrams/components.mmd)

## Navigation and language interaction

Header navigation and local calls to action use fragments to reach sections on the same page. The language controls are available at every viewport size. Each control has a stable test marker and an identifiable readable name. The selected language updates the current page rather than navigating away. The JavaScript layer leaves the URL fragment alone so a bookmarked location remains valid across languages.

The initial HTML language is English. A successful language selection updates the page's essential visible copy, accessible interface text, title and description, then flags the selected button. The language selection is page state. The design calls for no browser-side persistent storage, cookies or server requests for language changes. With JavaScript blocked, the default English content and in-page navigation remain available.

[Sitemap](diagrams/sitemap.mmd) · [Language sequence](diagrams/language-sequence.mmd)

## Responsive composition

A desktop view places headline and project context in a shared top region, then gives each profile section an anchor and a distinct reading area. A narrower view preserves the same source order and stacks the panels. The header places the brand first, the language controls second and the section links third. On mobile the section links wrap onto their own row, so tab order follows the visible order at both sizes. Section copy may grow independently in each language, so content containers size to their contents and remain readable without horizontal scrolling at 375 px.

[Desktop wireframe](diagrams/wireframe-desktop.mmd) · [Mobile wireframe](diagrams/wireframe-mobile.mmd)

## Design decisions

| Decision | Benefit | Trade-off |
| --- | --- | --- |
| Single semantic page using stable fragments | All required sections share one language picker and keep their location across a switch. Navigation works using native anchor behavior. | The document contains the full profile in one scroll. Larger profiles may need index links and eventually their own pages. |
| Local language dictionaries with default English HTML | An InfinityFree static upload can render English immediately, and switching uses no network or back-end logic. | The default HTML and the language dictionary entries must remain aligned when editing. The alternate languages require JavaScript. |
| Static files with plain HTML, CSS and JavaScript | The deployed source is simple to inspect, copy to the host and roll back. First paint does not depend on a framework or a font CDN. | Layout consistency, focus behavior and translation completeness need explicit review and browser checks. |
| Use external HTTPS profile links for contact | Visitors can initiate contact through a chosen platform. The portfolio has no message handling code or personal email address. | The links depend on the availability and policies of the external destinations. |

## Reuse and storage

The course template supplies repository structure and assignment markers. Runtime behavior uses browser-native HTML, CSS and JavaScript. The implementation uses local assets and OS fonts. [License inventory](../LICENSES.md) records any reused items. Page content is stored in UTF-8 files committed with the source. The browser and host may use their normal caching. The application has no account store, cookies or persistence of visitor input.
