import argparse
import csv
import functools
import json
import re
import threading
from datetime import datetime, timedelta, timezone
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from playwright.sync_api import sync_playwright


REPO = Path(__file__).resolve().parents[2]
EVIDENCE = REPO / 'docs/evidence'
SECTIONS = ('intro', 'education', 'subjects', 'activities', 'projects', 'plans', 'contact', 'privacy')
LANGS = ('en', 'kk', 'ru')
PUBLIC_CONTACT_LINKS = {'https://t.me/kukinj', 'https://github.com/kollei'}
TRANSLATION_SCRIPT_URL = re.compile(r'/content\.js(?:\?.*)?$')
LOCALES = {
    'kk': re.compile('[ӘҒҚҢӨҰҮҺІәғқңөұүһі]'),
    'ru': re.compile('[А-Яа-яЁё]'),
    'en': re.compile('[A-Za-z]'),
}
FIELDS = ('test_id', 'ac_id', 'category', 'steps', 'expected', 'actual', 'result', 'date', 'evidence', 'fix')
DATE = datetime.now(timezone(timedelta(hours=5))).date().isoformat()


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass


def switch(page, lang):
    page.get_by_test_id(f'lang-{lang}').click()
    assert page.locator('html').get_attribute('lang') == lang
    assert page.get_by_test_id(f'lang-{lang}').get_attribute('aria-pressed') == 'true'


def snapshot(page):
    return {
        'title': page.title(),
        'description': page.locator('meta[name="description"]').get_attribute('content'),
        'nav': page.locator('nav').all_inner_texts(),
        'sections': {section: page.locator(f'[data-section="{section}"]').inner_text() for section in SECTIONS},
    }


def validate_language(page, lang, default=None):
    observed = snapshot(page)
    assert observed['title'] and observed['description']
    assert observed['nav']
    assert all(value.strip() for value in observed['sections'].values())
    if lang == 'en':
        assert all(LOCALES[lang].search(value) for value in observed['sections'].values())
    else:
        expected_title = {'kk': 'Дала жазбалары', 'ru': 'Полевые заметки'}[lang]
        assert expected_title in observed['title'], observed['title']
        assert LOCALES[lang].search(observed['description']), observed['description']
        assert LOCALES[lang].search(' '.join(observed['nav'])), observed['nav']
        if lang == 'ru':
            assert all(LOCALES[lang].search(value) for value in observed['sections'].values()), observed
        else:
            assert sum(bool(LOCALES[lang].search(value)) for value in observed['sections'].values()) >= 6, observed
        if default:
            assert all(observed[key] != default[key] for key in ('title', 'description', 'nav')), observed
            unchanged = [key for key in SECTIONS if observed['sections'][key] == default['sections'][key]]
            assert not unchanged, f'untranslated sections: {unchanged}'
    return observed


def browser_case(browser, origin, check, *, viewport=None, js=True):
    with browser.new_context(viewport=viewport or {'width': 1440, 'height': 1000}, java_script_enabled=js) as ctx:
        page = ctx.new_page()
        page.set_default_timeout(3500)
        return check(page, origin)


def local_language(page, origin, lang):
    page.goto(origin)
    assert page.locator('html').get_attribute('lang') == 'en'
    baseline = validate_language(page, 'en')
    if lang == 'en':
        switch(page, 'ru')
        switch(page, 'en')
        assert snapshot(page) == baseline
    else:
        switch(page, lang)
    current = validate_language(page, lang, baseline)
    return f'{current["title"]}; 8 populated sections, navigation and description verified; lang={lang}'


def external_https_result(href):
    request = Request(href, headers={'User-Agent': 'Field Notes coursework link check'})
    try:
        connection = urlopen(request, timeout=8)
    except HTTPError as error:
        connection = error
    with connection as response:
        destination = urlparse(response.url)
        assert destination.scheme == 'https', response.url
        if response.status == 429:
            return f'{destination.hostname}: HTTP 429, profile content unverified'
        assert 200 <= response.status < 300, f'HTTP {response.status} for {href}'
        return f'{destination.hostname}: HTTP {response.status}'


def nav(page, origin):
    page.goto(origin)
    links = page.locator('nav a[href^="#"]').all()
    assert links, 'main navigation links were absent'
    targets = []
    for link in links:
        fragment = link.get_attribute('href')
        assert page.locator(fragment).count() == 1, fragment
        link.click()
        assert urlparse(page.url).fragment == fragment[1:], fragment
        assert page.locator(fragment).is_visible(), fragment
        targets.append(fragment)
    external_links = page.locator('main a[href^="https://"]').evaluate_all('(links) => links.map(a => a.href)')
    external = [external_https_result(href) for href in external_links]
    assert page.locator('a[href="#"]').count() == 0
    external_result = ', '.join(external) or 'no external links'
    return f'{len(targets)} navigation link(s) verified ({", ".join(targets)}); HTTPS destinations: {external_result}'


def fits_page(page):
    return page.evaluate('({w: document.documentElement.clientWidth, sw: document.documentElement.scrollWidth})')


def mobile(page, origin):
    page.goto(origin)
    measurements = []
    for lang in LANGS:
        switch(page, lang)
        assert all(page.locator(f'[data-section="{item}"]').is_visible() for item in SECTIONS)
        assert all(page.get_by_test_id(f'lang-{item}').is_visible() for item in LANGS)
        width = fits_page(page)
        assert width['sw'] <= width['w'], f'{lang}: {width}'
        clipped = page.locator('main h1, main h2, main h3').evaluate_all(
            '(items) => items.filter(item => item.scrollWidth > item.clientWidth + 1).map(item => item.textContent)'
        )
        assert not clipped, f'{lang}: heading clipping {clipped}'
        measurements.append(f'{lang} {width["sw"]}/{width["w"]}')
    return 'scroll width / viewport width (CSS px): ' + ', '.join(measurements)


def keyboard(page, origin):
    page.goto(origin)
    page.keyboard.press('Tab')
    skipped = page.locator(':focus')
    assert skipped.get_attribute('href', timeout=1000), 'first focus is not a named skip link'
    fragment = skipped.get_attribute('href')
    assert fragment.startswith('#') and page.locator(fragment).count() == 1
    assert page.locator(fragment).evaluate("(el) => el.matches('main') || el.closest('main')"), fragment
    assert skipped.evaluate("(el) => el.matches(':focus-visible')")
    box = skipped.bounding_box()
    assert box and box['x'] >= 0 and box['y'] >= 0, box
    page.keyboard.press('Enter')
    assert urlparse(page.url).fragment == fragment[1:]
    assert page.locator(fragment).evaluate('(el) => el === document.activeElement || el.contains(document.activeElement)')
    page.goto(origin)
    for _ in range(35):
        page.keyboard.press('Tab')
        test_id = page.evaluate("document.activeElement?.dataset.testid")
        if test_id == 'lang-kk':
            assert page.locator(':focus').evaluate("(el) => el.matches(':focus-visible')")
            page.keyboard.press('Enter')
            assert page.locator('html').get_attribute('lang') == 'kk'
            assert page.get_by_test_id('lang-kk').get_attribute('aria-pressed') == 'true'
            return f'Skip link focused visibly and targeted {fragment}; Tab and Enter selected Kazakh with pressed state'
    raise AssertionError('Kazakh control was not reached by Tab')


def mobile_keyboard_order(page, origin):
    page.goto(origin)
    first_controls = (
        page.locator('.skip-link'),
        page.locator('.site-header .brand'),
        *(page.get_by_test_id(f'lang-{lang}') for lang in ('kk', 'ru', 'en')),
        page.locator('nav a[href="#education"]'),
    )
    boxes = []
    for control in first_controls:
        page.keyboard.press('Tab')
        assert control.evaluate('(element) => element === document.activeElement'), control
        assert control.evaluate("(element) => element.matches(':focus-visible')"), control
        box = control.bounding_box()
        assert box and box['x'] >= 0 and box['y'] >= 0, box
        boxes.append(box)

    header_row = boxes[1:5]
    assert all(left['x'] < right['x'] for left, right in zip(header_row, header_row[1:])), header_row
    assert boxes[-1]['y'] >= max(box['y'] + box['height'] for box in header_row), boxes
    return 'At 375 px the focus order followed the visible layout: brand, KK/RU/EN controls, navigation'


def content(page, origin):
    page.goto(origin)
    approved = (REPO / 'docs/02_content_privacy.md').read_text(encoding='utf-8')
    assert 'KBTU' in approved and 'TSIS' in approved
    texts = [snapshot(page)['sections']]
    for lang in ('kk', 'ru'):
        switch(page, lang)
        texts.append(snapshot(page)['sections'])
    english = texts[0]
    metadata = json.loads((REPO / 'submission.json').read_text(encoding='utf-8'))
    published = '\n'.join(path.read_text(encoding='utf-8') for path in (REPO / 'src').iterdir() if path.suffix in ('.js', '.html', '.css'))
    assert all(not metadata[field] or metadata[field] not in published for field in ('student_id', 'group')), 'Submission-only metadata found in public source'
    assert 'kbtu' in english['education'].lower() or 'kazakh-british technical university' in english['education'].lower()
    assert any(word in english['projects'].lower() for word in ('tsis', 'portfolio', 'field notes'))
    assert 'Balapash Aslan' in english['intro'], english['intro']
    assert 'computer science' in english['education'].lower(), english['education']
    for language, locale in zip(LANGS, texts, strict=True):
        assert 'Balapash Aslan' in locale['intro'], f'{language}: {locale["intro"]}'
        assert '67' in locale['education'], f'{language}: {locale["education"]}'
        joined = '\n'.join(locale.values())
        assert not re.search(r'\b\d{12}\b|(?:\+7\s*)?\(\d{3}\)\s*\d{3}[- ]\d{2}[- ]\d{2}', joined)
    return 'Verified approved name, KBTU, Computer Science and School No. 67; student ID and group absent from site source; no private identifier patterns in locale snapshots'


def contact_copy(page):
    contact = page.locator('[data-section="contact"]')
    privacy = page.locator('[data-section="privacy"]')
    links = contact.locator('a[href]').evaluate_all('(links) => links.map(a => a.getAttribute("href"))')
    assert len(links) == len(PUBLIC_CONTACT_LINKS) and set(links) == PUBLIC_CONTACT_LINKS, links
    assert len(contact.inner_text().strip()) > 20
    assert len(privacy.inner_text().strip()) > 20
    assert page.locator('form, input, textarea').count() == 0
    return (contact.inner_text(), privacy.inner_text())


def contact_privacy(page, origin):
    page.goto(origin)
    results = []
    for lang in LANGS:
        switch(page, lang)
        results.append(contact_copy(page))
    assert len({contact for contact, _ in results}) == len(LANGS)
    assert len({privacy for _, privacy in results}) == len(LANGS)
    return 'Approved Telegram and GitHub destinations and localized privacy copy verified in all three languages; no contact form or personal-data inputs'


def fallback_contact_privacy(page, origin):
    page.goto(origin)
    assert page.locator('html').get_attribute('lang') == 'en'
    contact_copy(page)
    return 'The same contact links and privacy information remained available with JavaScript disabled'


def site_assets(page, origin):
    errors, requests, responses = [], [], {}
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('requestfailed', lambda request: errors.append(f'{request.url}: {request.failure}'))
    page.on('request', lambda request: requests.append(request.url))
    page.on('response', lambda response: responses.update({response.url: response.status}))
    response = page.goto(origin, wait_until='networkidle')
    assert response.ok, response.status
    for lang in LANGS:
        switch(page, lang)
    assert not errors, errors
    assert all(status < 400 for status in responses.values()), responses
    for url in requests:
        assert urlparse(url).netloc == urlparse(origin).netloc, f'third-party request: {url}'
    assert page.locator('meta[charset]').get_attribute('charset').lower() == 'utf-8'
    assert 'width=device-width' in page.locator('meta[name=viewport]').get_attribute('content')
    assert page.locator('img:not([alt])').count() == 0
    assert page.locator('img.hero-art').get_attribute('alt') == ''
    assert all(page.locator('img').evaluate_all('(imgs) => imgs.map(i => i.complete && i.naturalWidth > 0)'))
    assert not page.locator('script[src^="http:"], img[src^="http:"], link[href^="http:"]').count()
    return f'{len(requests)} first-party requests; asset responses successful; UTF-8, viewport and image alt attributes present; no script or resource errors'


def no_js(page, origin):
    page.goto(origin)
    assert page.locator('html').get_attribute('lang') == 'en'
    validate_language(page, 'en')
    link = page.locator('nav a[href="#projects"]').first
    if link.count() == 0:
        link = page.locator('nav a[href^="#"]').first
    target = link.get_attribute('href')
    link.click()
    assert urlparse(page.url).fragment == target[1:]
    assert page.locator(target).is_visible()
    return f'English HTML, metadata and all 8 sections read without scripts; native {target} navigation worked'


def script_failure(page, origin):
    failed = []
    def block(route):
        if route.request.resource_type == 'script':
            failed.append(route.request.url)
            route.abort('failed')
        else:
            route.continue_()
    page.route('**/*', block)
    result = no_js(page, origin)
    assert failed, 'no script requests were intercepted'
    return f'Blocked {len(failed)} script request(s). {result}'


def catalog_failure(page, origin):
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.route(TRANSLATION_SCRIPT_URL, lambda route: route.abort('failed'))
    fallback = no_js(page, origin)
    buttons = [page.get_by_test_id(f'lang-{lang}') for lang in ('kk', 'ru')]
    exposed = [button for button in buttons if button.is_visible() and button.is_enabled()]
    for button in exposed:
        button.click()
    assert not errors, '; '.join(errors)
    assert not exposed, 'Unavailable language choices remained actionable'
    assert page.locator('.language-status').is_visible()
    return f'Catalog blocked; unavailable controls hidden or disabled; no script error. {fallback}'


def incomplete_catalog(page, origin, *, blank=False):
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    source = (REPO / 'src/content.js').read_text(encoding='utf-8')
    replacement = "    contactText: '  ',\n" if blank else ''
    source, removals = re.subn(r"(?m)^    contactText: '[^'\n]+',\n", replacement, source, count=1)
    assert removals == 1, 'Unable to construct incomplete catalog for this test'
    page.route(TRANSLATION_SCRIPT_URL, lambda route: route.fulfill(body=source, content_type='application/javascript'))
    fallback = no_js(page, origin)
    assert page.locator('.language-status').is_visible()
    assert all(not page.get_by_test_id(f'lang-{lang}').is_visible() for lang in LANGS)
    assert not errors, '; '.join(errors)
    defect = 'blank' if blank else 'missing'
    return f'One required translation {defect}; fallback status visible and all switches hidden; no script errors. {fallback}'


def private_storage(page, origin):
    page.goto(origin)
    for locale in ('kk', 'ru', 'en'):
        switch(page, locale)
    storage = page.evaluate("""async () => ({
      local: localStorage.length,
      session: sessionStorage.length,
      indexedDB: (await indexedDB.databases()).length
    })""")
    assert not any(storage.values()), storage
    assert not page.context.cookies(), 'Unexpected cookies'
    assert not page.locator('form, input, textarea').count()
    return 'No cookies, local/session storage or IndexedDB entries after using all languages; no data-entry forms'


def anchor_language(page, origin):
    page.goto(f'{origin}#education')
    assert page.locator('#education').is_visible()
    for lang in ('kk', 'ru', 'en'):
        switch(page, lang)
        assert urlparse(page.url).fragment == 'education'
        assert page.locator('#education').is_visible()
    return '#education remained in the URL for KK, RU and EN'


def anchor_header_regression(page, origin):
    page.goto(origin)
    switch(page, 'kk')
    page.locator('nav a[href="#education"]').click()
    assert urlparse(page.url).fragment == 'education'
    below_header = """() => {
      const heading = document.querySelector('[data-section="education"] h2').getBoundingClientRect();
      const header = document.querySelector('.site-header').getBoundingClientRect();
      return heading.top >= header.bottom && heading.bottom <= innerHeight;
    }"""
    page.wait_for_function(below_header, timeout=3000)
    switch(page, 'ru')
    page.wait_for_function(below_header, timeout=3000)
    assert urlparse(page.url).fragment == 'education'
    assert page.get_by_test_id('lang-ru').evaluate('(button) => document.activeElement === button')
    return 'At 1440×800, Russian switch preserved #education, focus and heading position below the sticky header'


def axe_audit(page, origin, axe_path):
    page.goto(origin)
    page.add_script_tag(path=axe_path)
    result = page.evaluate("""async () => {
      const results = await axe.run({runOnly: {
        type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']
      }});
      return {
        passes: results.passes.length,
        incomplete: results.incomplete.map(item => item.id),
        violations: results.violations.map(item => ({
          id: item.id, nodes: item.nodes.map(node => node.target)
        }))
      };
    }""")
    assert not result['violations'], json.dumps(result['violations'], ensure_ascii=False)
    return f'{result["passes"]} axe rules passed; no detected violations; manual-review flags: {", ".join(result["incomplete"]) or "none"}'


def browser_matrix(browser, origin):
    results = []
    for viewport in ({'width': 1440, 'height': 1000}, {'width': 375, 'height': 812}):
        def check(page, url):
            page.goto(url)
            for lang in ('kk', 'ru', 'en'):
                switch(page, lang)
                assert fits_page(page)['sw'] <= fits_page(page)['w'], f'{lang}: {fits_page(page)}'
            return [viewport['width'], *LANGS]
        results.append(browser_case(browser, origin, check, viewport=viewport))
    return f'{browser.browser_type.name} {browser.version}, 1440px and 375px, all 3 languages; no overflow'


def records_check(rows):
    with (REPO / 'docs/requirements.csv').open() as handle:
        criteria = {line['id'] for line in csv.DictReader(handle) if line['type'] == 'AC'}
    mapped = {row['ac_id'] for row in rows} | {'AC-12'}
    assert criteria and criteria <= mapped, sorted(criteria - mapped)
    required = ('README.md', 'AGENTS.md', 'LICENSES.md', 'submission.json', 'src/index.html',
        'docs/01_requirements.md', 'docs/02_content_privacy.md', 'docs/03_design.md',
        'docs/04_testing.md', 'docs/05_ai_review.md', 'docs/06_deployment.md',
        'docs/07_reflection.md', 'docs/08_checkpoints.md', 'docs/tests.csv')
    missing = [path for path in required if not (REPO / path).is_file()]
    assert not missing, missing
    assert len(list((REPO / 'docs/diagrams').glob('*.mmd'))) + len(list((REPO / 'docs/diagrams').glob('*.puml'))) >= 2
    return f'{len(criteria)} criteria mapped; working source, documentation and editable diagrams located'


def screenshots(browser, origin):
    def desktop(page, url):
        page.goto(url, wait_until='networkidle')
        page.screenshot(path=EVIDENCE / 'desktop-en.png', full_page=False, animations='disabled')
    def localized(page, url):
        page.goto(url, wait_until='networkidle')
        switch(page, 'kk')
        page.evaluate('window.scrollTo(0, 0)')
        page.screenshot(path=EVIDENCE / 'mobile-kk.png', full_page=False, animations='disabled')
        switch(page, 'ru')
        page.locator('[data-section="projects"]').scroll_into_view_if_needed()
        page.screenshot(path=EVIDENCE / 'mobile-ru-projects.png', full_page=False, animations='disabled')
    browser_case(browser, origin, desktop)
    browser_case(browser, origin, localized, viewport={'width': 375, 'height': 812})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--quick', action='store_true', help='Do not write submitted evidence')
    parser.add_argument('--axe-core', type=Path, required=True, help='Path to axe-core/axe.min.js')
    parser.add_argument('--chromium', type=Path, help='Use an installed Chromium instead of the Playwright browser')
    args = parser.parse_args()
    if not args.axe_core.is_file():
        parser.error('--axe-core must point to an existing axe.min.js file')
    handler = functools.partial(QuietHandler, directory=REPO / 'src')
    server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    origin = f'http://127.0.0.1:{server.server_port}/'
    rows = []
    log_rel = 'docs/evidence/browser-results.txt'

    def run(identifier, ac, category, steps, expected, fn, evidence=log_rel, fix=''):
        try:
            actual, result = fn(), 'PASS'
        except Exception as error:
            detail = str(error).strip().splitlines()[0] if str(error).strip() else type(error).__name__
            actual, result = detail, 'FAIL'
        rows.append(dict(zip(FIELDS, (identifier,ac,category,steps,expected,actual,result,DATE,evidence,fix), strict=True)))
        print(f'{identifier} {result} {actual}', flush=True)

    with sync_playwright() as p:
        chromium = p.chromium.launch(executable_path=args.chromium)
        try:
            firefox = p.firefox.launch()
        except Exception as error:
            firefox = None
            firefox_error = str(error).splitlines()[0]
        print(f'Local Python static server; Chromium {chromium.version}; Firefox {firefox.version if firefox else "unavailable"}')
        c = functools.partial(browser_case, chromium, origin)
        for number, lang in enumerate(('kk', 'ru', 'en'), 1):
            run(f'T-{number:02}', f'AC-{number:02}', 'language', f'Open the site and select {lang.upper()}; inspect visible copy and metadata', 'All eight sections, navigation and metadata use the selected language', lambda locale=lang: c(lambda page, url: local_language(page, url, locale)))
        run('T-04', 'AC-04', 'navigation', 'Follow each in-page navigation and published external link', 'Internal targets are unique and available; external destinations are reachable over HTTPS', lambda: c(nav))
        run('T-05', 'AC-05', 'responsive', 'At 375 CSS px, select each language and measure scroll width', 'Controls and sections are visible; no horizontal overflow', lambda: c(mobile, viewport={'width': 375, 'height': 812}))
        def keyboard_results():
            desktop_result = c(keyboard)
            mobile_result = c(mobile_keyboard_order, viewport={'width': 375, 'height': 812})
            return f'{desktop_result}. {mobile_result}'

        run('T-06', 'AC-06', 'accessibility', 'Use Tab and Enter on desktop; compare Tab order with the 375 px layout', 'Focus is visible, skip reaches main, pressed state updates and mobile focus follows visual order', keyboard_results)
        run('T-07', 'AC-07', 'privacy-content', 'Cross-check all locale snapshots with the approved content inventory', 'Published facts are supported; private values are absent', lambda: c(content))
        def contact_results():
            translated_result = c(contact_privacy)
            fallback_result = c(fallback_contact_privacy, js=False)
            return f'{translated_result}. {fallback_result}'

        run('T-08', 'AC-08', 'privacy-contact', 'Inspect contact links, privacy copy and form fields in all languages and in the no-script fallback', 'Only the approved Telegram and GitHub links are published; privacy copy remains visible and the site contains no form', contact_results)
        def deployed():
            metadata = json.loads((REPO / 'submission.json').read_text(encoding='utf-8'))
            url = metadata.get('site_url', '')
            if not urlparse(url).hostname:
                raise AssertionError('No verified InfinityFree site URL is recorded in submission.json. See docs/06_deployment.md for deployment status.')
            assert urlparse(url).scheme == 'https', f'Public site is not HTTPS: {url}'
            assert firefox, firefox_error
            values = [browser_matrix(engine, url) for engine in (chromium, firefox)]
            def live_assets(page, address):
                broken = []
                page.on('response', lambda response: broken.append(str(response.status) + ' ' + response.url) if response.status >= 400 or response.url.startswith('http:') else None)
                page.on('requestfailed', lambda request: broken.append(request.url))
                response = page.goto(address, wait_until='networkidle')
                assert response.ok and page.url.startswith('https://') and not broken, broken
                return nav(page, address)
            values.append(browser_case(chromium, url, live_assets, viewport={'width': 375, 'height': 812}))
            return ' | '.join(values)
        run('T-09', 'AC-09', 'deployed-site', 'Check for the public InfinityFree URL and, when supplied, run Chromium and Firefox over HTTPS', 'Public HTTPS site loads in both engines and viewport sizes; assets and links work', deployed, fix='Repeat the hosted checks when the InfinityFree HTTPS deployment is available.')
        run('T-10', 'AC-10', 'graceful-failure', 'Disable JavaScript and follow a native section link', 'English content, metadata and section links remain available', lambda: c(no_js, js=False))
        run('T-11', 'AC-11', 'language-navigation', 'Open #education directly, then switch through KK, RU and EN', 'Address fragment and original section remain available', lambda: c(anchor_language))
        run('T-12', 'AC-12', 'maintainability', 'Compare criterion IDs with this traceability log and locate source and working evidence', 'Every AC has an execution result or recorded execution gap', lambda: records_check(rows))
        run('T-13', '', 'security-assets', 'Capture resource requests and errors; inspect media and encoding in Chromium', 'Only successful first-party assets load locally; no script errors; correct metadata and alt attributes', lambda: c(site_assets))
        run('T-14', '', 'accessibility-audit', 'Run axe-core WCAG 2.0/2.1 A and AA checks on desktop English', 'No automatically detected violations', lambda: c(lambda page, origin: axe_audit(page, origin, args.axe_core)))
        run('T-15', '', 'browser-compatibility', 'Switch through all three languages at 1440 and 375 CSS px in Firefox', 'Correct language and no overflow at both widths', lambda: browser_matrix(firefox, origin) if firefox else (_ for _ in ()).throw(AssertionError(firefox_error)))
        run('T-16', '', 'graceful-failure', 'Abort JavaScript resource requests and verify content and anchors', 'English content and navigation survive missing scripts', lambda: c(script_failure))
        run('T-17', '', 'browser-compatibility', 'Switch through all three languages at 1440 and 375 CSS px in Chromium', 'Correct language and no overflow at both widths', lambda: browser_matrix(chromium, origin))
        run('T-18', '', 'graceful-failure', 'Block the translation catalog alone and inspect language controls and script errors', 'English fallback remains usable; unavailable language choices cannot be activated', lambda: c(catalog_failure), fix='Language buttons remain hidden until the catalog is loaded and validated.')
        run('T-19', '', 'privacy-storage', 'Switch languages and inspect browser cookies and storage', 'No browser storage or form is used', lambda: c(private_storage))
        run('T-20', '', 'graceful-failure', 'Replace the catalog with a copy missing one required translation key', 'English fallback remains usable and switching remains unavailable', lambda: c(incomplete_catalog))
        run('T-21', 'AC-11', 'language-navigation', 'At 1440×800 switch to KK, open Education and select Russian', 'Heading stays below the sticky header; fragment and focus are preserved', lambda: c(anchor_header_regression, viewport={'width': 1440, 'height': 800}), fix='Reposition the visible fragment only if translation changes push it behind the header or beyond the viewport.')
        run('T-22', '', 'graceful-failure', 'Replace one catalog translation with whitespace and load the page', 'English fallback is available and untranslated choices stay hidden', lambda: c(lambda page, origin: incomplete_catalog(page, origin, blank=True)))
        if not args.quick:
            screenshots(chromium, origin)
        if firefox:
            firefox.close()
        chromium.close()
    server.shutdown()

    if not args.quick:
        by_id = {row['test_id']: row for row in rows}
        by_id['T-01']['evidence'] = 'docs/evidence/mobile-kk.png'
        by_id['T-02']['evidence'] = 'docs/evidence/mobile-ru-projects.png'
        by_id['T-03']['evidence'] = 'docs/evidence/desktop-en.png'
        by_id['T-05']['evidence'] = 'docs/evidence/mobile-kk.png'
        register = REPO / 'docs/tests.csv'
        recorded_checks = []
        if register.exists():
            with register.open(encoding='utf-8', newline='') as handle:
                recorded_checks = [row for row in csv.DictReader(handle) if row['test_id'] not in by_id]
        with register.open('w', encoding='utf-8', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
            writer.writerows(recorded_checks)
        lines = [f'Field Notes browser verification — {DATE} (UTC+5)',
            'Scope: local Python static server, Chromium and Firefox via Playwright.',
            'Local screenshots document the browser checks. Hosted, manual and cache checks have their own evidence files.',
            '']
        for row in rows:
            lines.append(f'{row["test_id"]} {row["result"]} [{row["category"]}] — {row["actual"]}')
        (REPO / log_rel).write_text('\n'.join(lines) + '\n', encoding='utf-8')

    deployment = json.loads((REPO / 'submission.json').read_text(encoding='utf-8')).get('site_url', '')
    failed = [row for row in rows if row['result'] == 'FAIL']
    return int(any(row['test_id'] != 'T-09' or urlparse(deployment).hostname for row in failed))


if __name__ == '__main__':
    raise SystemExit(main())
