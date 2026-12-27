from pathlib import Path
from html import escape
import json
import re
import hashlib
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'source/content.json').read_text(encoding='utf-8'))
CAT = (ROOT / 'assets/cat-q.svg').read_text(encoding='utf-8').strip()
CAT = CAT.replace('<svg ', '<svg class="logo-q" aria-hidden="true" focusable="false" ')
CAT = re.sub(r'fill="#[0-9a-fA-F]{6}"', 'fill="currentColor"', CAT)
ORDER = list(DATA['en']['scopes'])
CASES = ['regression', 'team', 'tooling', 'ai-workflow']
PAGES = ['work', 'about', 'faq', 'packages', 'contact']
LAYOUT = 'side'


def e(value):
    return escape(str(value), quote=True)


def write_utf8(path, content):
    with path.open('w', encoding='utf-8', newline='\n') as destination:
        destination.write(content)


def asset(name):
    digest = hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:10]
    return f'/assets/{name}?v={digest}'


def logo():
    return f'<a class="site-logo" href="index.html" aria-label="PurrfectQA">Purrfect<span class="logo-qa">{CAT}<span class="logo-a">A</span></span></a>'


def photo(prefix, cropped=False):
    priority = ' fetchpriority="high"' if cropped else ''
    image = f'<img src="/assets/portrait.jpg" alt="Tatiana Kashitsyna" width="1200" height="1800" decoding="async" class="portrait"{priority}>'
    return f'<span class="portrait-crop">{image}</span>' if cropped else image


def languages(c, lang, page):
    en = '../' + page if lang == 'sr' else './' + page
    sr = './' + page if lang == 'sr' else 'sr/' + page
    en_current = ' aria-current="page"' if lang == 'en' else ''
    sr_current = ' aria-current="page"' if lang == 'sr' else ''
    return f'''<nav class="languages" aria-label="{c['language']}">
  <a href="{en}" data-language-link lang="en" hreflang="en"{en_current}>EN</a>
  <span aria-hidden="true">/</span>
  <a href="{sr}" data-language-link lang="sr-Latn" hreflang="sr-Latn"{sr_current}>SR</a>
</nav>'''



SITE_URL = 'https://purrfectqa.github.io/'


def page_url(language, page):
    folder = 'sr/' if language == 'sr' else ''
    return SITE_URL + folder + ('' if page == 'index.html' else page)


def metadata(c, title, page):
    language = 'sr' if c['_lang'] == 'sr-Latn' else 'en'
    canonical = page_url(language, page)
    description = e(c['intro'])
    full_title = e(title + ' — PurrfectQA')
    return f'''<meta name="robots" content="index,follow">
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{page_url('en', page)}">
  <link rel="alternate" hreflang="sr-Latn" href="{page_url('sr', page)}">
  <link rel="alternate" hreflang="x-default" href="{page_url('en', page)}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="PurrfectQA">
  <meta property="og:title" content="{full_title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE_URL}assets/share.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="PurrfectQA">
  <meta name="twitter:card" content="summary_large_image">'''


def head(c, prefix, palette, title, page="index.html"):
    return f'''<!doctype html>
<html lang="{c['_lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  {metadata(c, title, page)}
  <meta name="description" content="{e(c['intro'])}">
  <meta name="theme-color" content="{DATA['palettes'][palette]['background']}">
  <title>{e(title)} — PurrfectQA</title>
  <script>document.documentElement.classList.add('js');</script>
  <link rel="icon" href="{asset('favicon.svg')}" type="image/svg+xml">
  <link rel="stylesheet" href="{asset('field.css')}">
  <link rel="stylesheet" href="{asset('palettes.css')}">
  <link rel="stylesheet" href="{asset('layout.css')}">
  <script src="{asset('field.js')}" defer></script>
</head>
<body data-palette="{palette}" data-layout="{LAYOUT}">
<a class="skip-link" href="#main">{c['skip']}</a>'''


def header(c, lang, page, home):
    enhanced = ' data-sheet="work"' if home else ''
    about_enhanced = ' data-sheet="about"' if home else ''
    faq_enhanced = ' data-sheet="faq"' if home else ''
    return f'''<header class="site-header">
  {languages(c, lang, page)}
  {logo()}
  <nav class="site-navigation" aria-label="{'Main navigation' if lang == 'en' else 'Glavna navigacija'}">
    <a href="work.html"{enhanced}>{c['workNav']}</a>
    <a href="about.html"{about_enhanced}>{c['aboutNav']}</a>
    <a href="faq.html"{faq_enhanced}>{c['faqNav']}</a>
  </nav>
</header>'''


def footer(c):
    return f'''<footer class="site-footer">
  <p>{c['legal']}</p>
  <a href="{DATA['linkedin']}" target="_blank" rel="me noopener noreferrer">LinkedIn</a>
</footer>'''


def booking_link(c):
    booking = DATA['booking']
    url = booking['url']
    if not url:
        return ''
    parsed = urlsplit(url)
    valid_path = (
        parsed.hostname == 'calendar.google.com' and '/appointments/schedules/' in parsed.path
        or parsed.hostname == 'calendar.app.google' and bool(parsed.path.strip('/'))
    )
    if parsed.scheme != 'https' or parsed.username or parsed.password or not valid_path:
        raise ValueError('Booking URL must be a Google Calendar appointment booking page.')
    label = c['bookingLabel'].format(minutes=booking['durationMinutes'])
    return f'<a class="booking-link" href="{e(url)}" target="_blank" rel="noopener noreferrer" aria-label="{e(label)}">{e(c["bookingAction"])}</a>'


def booking_option(c):
    link = booking_link(c)
    if not link:
        return ''
    note = c['bookingNote'].format(minutes=DATA['booking']['durationMinutes'])
    return f'<div class="booking-option">{link}<p>{e(note)}</p></div>'


def scope_content(c, key, mobile=False):
    s = c['scopes'][key]
    heading = 'h2'
    checks = ''.join(f'<li>{e(item)}</li>' for item in s['checks'])
    case_link = f'\n    <a href="work.html#case-ai-workflow">{e(s["caseLink"])}</a>' if 'caseLink' in s else ''
    return f'''<{heading}>{s['heading']}</{heading}>
  <p class="scope-description">{s['body']}</p>
  <p class="scope-outcome"><strong>{c['deliverable']}</strong>{s['output']}</p>
  <details class="scope-detail"><summary>{e(c['checksLabel'])}</summary><ul>{checks}</ul></details>
  <div class="scope-actions">
    <a class="scope-contact" href="contact.html?scope={key}" data-sheet="contact" data-contact-service="{key}">{c['scopeAction']}</a>{case_link}
  </div>'''


def case_list(c, modal):
    output = []
    title_tag = 'h3' if modal else 'h2'
    label_tag = 'h4' if modal else 'h3'
    for key in CASES:
        case = c['cases'][key]
        opened = not modal
        links = ''.join(
            f'<a href="{e(item["url"])}" target="_blank" rel="noopener noreferrer">{e(item["label"])}</a>'
            for item in case.get('links', [])
        )
        links = f'\n    <div class="scope-actions">{links}</div>' if links else ''
        output.append(f'''<details class="case" id="case-{key}" data-case-entry="{key}"{' open' if opened else ''}>
  <summary><{title_tag}>{case['short']}</{title_tag}></summary>
  <div class="case-prose">
    <p>{case['context']}</p>
    <{label_tag}>{c['roleLabel']}</{label_tag}>
    <p>{case['action']}</p>
    <{label_tag}>{c['resultLabel']}</{label_tag}>
    <p class="case-result">{case['result']}</p>{links}
  </div>
</details>''')
    return '\n'.join(output)


def page_content(c, kind, prefix, modal=False):
    if kind == 'packages':
        return engagements(c)
    if kind == 'work':
        return case_list(c, modal)
    if kind == 'faq':
        return faq(c)
    if kind == 'about':
        return f'''<div class="about-content">
  {photo(prefix)}
  <div class="about-copy">
    <p class="about-lead">{c['aboutLead']}</p>
    <p>{c['aboutText']}</p>
    <p>{c['aboutMore']}</p>
    <p>{c['aboutScope']}</p>
    <a href="{DATA['linkedin']}" target="_blank" rel="me noopener noreferrer">{c['backgroundLink']}</a>
  </div>
</div>'''
    return f'''<div class="contact-content">
  <p class="sheet-intro" data-contact-intro>{c['contactIntro']}</p>
{booking_option(c)}
  <a class="email-address" href="mailto:{DATA['email']}">{DATA['email']}</a>
  <div class="copy-row enhance-only">
    <button type="button" class="copy-email" data-copy>{c['copy']}</button>
    <span role="status" aria-live="polite"></span>
  </div>
  <p class="agreement">{c['agreement']}</p>
  <a class="contact-packages" href="packages.html" data-sheet="packages">{e(c['packagesLink'])}</a>
</div>'''


def sheets(c, prefix):
    pieces = []
    for kind in PAGES:
        title = c[kind + 'Title']
        pieces.append(f'''<dialog class="sheet" id="{kind}-dialog" aria-labelledby="{kind}-dialog-heading">
  <div class="sheet-header">
    <h2 id="{kind}-dialog-heading" tabindex="-1"{' data-contact-title' if kind == 'contact' else ''}>{title}</h2>
    <button type="button" class="sheet-close" aria-label="{c['closeLabel']}" data-close>{c['close']} <span aria-hidden="true">×</span></button>
  </div>
  <div class="sheet-body">{page_content(c, kind, prefix, True)}</div>
</dialog>''')
    return '\n'.join(pieces)


def config(c, home):
    public = {key: c[key] for key in ['copied', 'copyFailed']}
    public['email'] = DATA['email']
    public['scopes'] = {key: {'title': s['title']} for key, s in c['scopes'].items()}
    public['home'] = home
    public['contact'] = {'title': c['contactTitle'], 'intro': c['contactIntro']}
    public['toolingContact'] = c['toolingContact']
    public['packages'] = {key: {'title': item['title'], 'intro': item['contact']} for key, item in c['packages'].items()}
    safe = json.dumps(public, ensure_ascii=False).replace('<', chr(92) + 'u003c')
    return f'<script type="application/json" id="page-config">{safe}</script>\n</body>\n</html>\n'


def collaboration(c):
    tools = '\n'.join(f'''<div class="tool-group">
      <dt>{e(group['label'])}</dt>
      <dd>{e(group['items'])}</dd>
    </div>''' for group in c['tools'])
    steps = '\n'.join(f'''<li>
      <h3>{e(step['title'])}</h3>
      <p>{e(step['body'])}</p>
    </li>''' for step in c['process'])
    return f'''<div class="collaboration">
  <section class="working-tools" aria-labelledby="tools-heading">
    <h2 id="tools-heading">{e(c['toolsTitle'])}</h2>
    <dl class="tool-list">{tools}</dl>
  </section>
  <section class="working-process" aria-labelledby="process-heading">
    <h2 id="process-heading">{e(c['processTitle'])}</h2>
    <ol class="process-list">{steps}</ol>
  </section>
</div>'''


def recommendations(c):
    entries = '\n'.join(f'''<figure class="recommendation">
      <blockquote cite="{e(DATA['linkedin'])}" lang="en"><p>“{e(item['quote'])}”</p></blockquote>
      <figcaption>
        <p class="recommendation-name">{e(item['name'])}</p>
        <p class="recommendation-role" lang="en">{e(item['role'])}</p>
        <a href="{e(DATA['linkedin'])}" target="_blank" rel="noopener noreferrer">{e(c['recommendationSource'])}</a>
      </figcaption>
    </figure>''' for item in DATA['recommendations'])
    return f'''<section class="recommendations" aria-labelledby="recommendations-heading">
  <h2 id="recommendations-heading">{e(c['recommendationsTitle'])}</h2>
  <div class="recommendation-list">{entries}</div>
</section>'''


def faq(c):
    entries = '\n'.join(f'''<div class="faq-item">
      <dt>{e(item['question'])}</dt>
      <dd>{e(item['answer'])}</dd>
    </div>''' for item in c['faq'])
    return f'<dl class="faq-list">{entries}</dl>'


def engagements(c):
    rows = []
    for key, terms in DATA['packages'].items():
        item = c['packages'][key]
        period = c['packageMonth'] if terms['billing'] == 'month' else c['packageProject']
        outputs = ''.join(f'<li>{e(line)}</li>' for line in item['outputs'])
        details = ''.join(f'<li>{e(line)}</li>' for line in item['details'])
        fee = f"{terms['fee']:,}".replace(',', '\u202f')
        rows.append(f'''<article class="engagement" id="package-{key}" aria-labelledby="package-{key}-heading">
    <div class="engagement-terms"><h3 id="package-{key}-heading">{e(item['title'])}</h3>
      <p class="package-price">€{fee}<span>{e(period)}</span></p>
      <p class="package-capacity">{terms['hours']} {e(c['packageHour'])}<br>{e(item['timing'])}</p>
    </div>
    <div class="engagement-copy"><p>{e(item['body'])}</p>
      <p class="package-output-label">{e(c['packageOutput'])}</p><ul>{outputs}</ul>
      <details class="package-detail"><summary>{e(c['packageDetails'])}</summary><ul>{details}</ul></details>
      <a class="scope-contact" href="contact.html?package={key}" data-sheet="contact" data-contact-package="{key}">{e(c['packageAction'])}</a>
    </div>
  </article>''')
    return f'''<section class="engagements" id="packages" aria-label="{e(c['packagesTitle'])}">
  <div class="section-intro"><p>{e(c['packagesIntro'])}</p></div>
  {''.join(rows)}
  <p class="packages-note">{e(c['packagesNote'])}</p>
  <p class="nda-note">{e(c['nda'])}</p>
</section>'''


def render_home(c, lang, prefix, palette):
    controls = []
    panels = []
    mobile = []
    for key in ORDER:
        s = c['scopes'][key]
        active = ' data-active' if key == 'requirements' else ''
        controls.append(f'<a class="topic topic-{key}" id="tab-{key}" href="#panel-{key}" data-topic="{key}"{active}>{s["title"]}</a>')
        panels.append(f'<section class="scope-pane" id="panel-{key}" data-pane="{key}"{active}>{scope_content(c, key)}</section>')
        mobile.append(f'''<details class="mobile-area" name="review-area" data-mobile-area="{key}">
  <summary><span class="area-title">{s['title']}</span><span class="disclosure-mark" aria-hidden="true"></span></summary>
  <div class="mobile-scope">{scope_content(c, key, True)}</div>
</details>''')
    return head(c, prefix, palette, c['title']) + f'''
<div class="site-shell">
{header(c, lang, 'index.html', True)}
<main class="field-main" id="main">
  <div class="introduction">
    <h1>{c['title']}</h1>
    <p class="intro-copy">{c['intro']}</p>
    <p class="audience">{c['audience']}</p>
    <div class="intro-actions"><a class="primary-action" href="contact.html" data-sheet="contact">{e(c['contactNav'])}</a><a href="packages.html" data-sheet="packages">{e(c['packagesLink'])}</a></div>
    <div class="identity">
      {photo(prefix, True)}
      <div class="identity-copy"><p class="person-name">{DATA['name']}</p><p>{c['role']}<br>{c['since']}</p>{booking_link(c)}<a href="work.html" data-sheet="work">{c['identityLink']}</a></div>
    </div>
    <p class="intro-nda">{e(c['nda'])}</p>
  </div>
  <div class="review-workspace">
    <p class="choose-label" id="choose-area">{c['choose']}</p>
    <div class="desktop-workspace">
      <nav class="topic-field" aria-labelledby="choose-area" data-topic-list>
        {''.join(controls)}
      </nav>
      <div class="scope-reading">{''.join(panels)}</div>
    </div>
    <div class="mobile-workspace">{''.join(mobile)}</div>
  </div>
  {collaboration(c)}
  {recommendations(c)}
</main>
{footer(c)}
</div>
{sheets(c, prefix)}
''' + config(c, True)


def render_page(c, lang, prefix, palette, kind):
    return head(c, prefix, palette, c[kind + 'Title'], kind + '.html') + f'''
<div class="site-shell reading-shell">
{header(c, lang, kind + '.html', False)}
<main class="reading-page" id="main">
  <a class="back-link" href="index.html">← {c['back']}</a>
  <h1{' data-contact-title' if kind == 'contact' else ''}>{c[kind + 'Title']}</h1>
  {page_content(c, kind, prefix)}
</main>
{footer(c)}
</div>
''' + config(c, False)


def build():
    rules = []
    for key, palette in DATA['palettes'].items():
        variables = '\n'.join(f'  --{name}: {palette[name]};' for name in ['background', 'surface', 'ink', 'muted', 'accent', 'line'])
        rules.append(f'body[data-palette="{key}"] {{\n  color-scheme: {palette["scheme"]};\n{variables}\n}}')
    write_utf8(ROOT/'assets/palettes.css', '\n\n'.join(rules)+'\n')
    urls = []
    for language in ['en', 'sr']:
        content = dict(DATA[language], _lang='sr-Latn' if language == 'sr' else 'en')
        destination = ROOT/'sr' if language == 'sr' else ROOT
        destination.mkdir(parents=True, exist_ok=True)
        prefix = '../' if language == 'sr' else ''
        write_utf8(destination/'index.html', render_home(content, language, prefix, 'petrol'))
        urls.append(page_url(language, 'index.html'))
        for kind in PAGES:
            page = kind+'.html'
            write_utf8(destination/page, render_page(content, language, prefix, 'petrol', kind))
            urls.append(page_url(language, page))
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += ''.join(f'  <url><loc>{e(url)}</loc></url>\n' for url in urls)
    write_utf8(ROOT/'sitemap.xml', sitemap+'</urlset>\n')
    write_utf8(ROOT/'robots.txt', 'User-agent: *\nAllow: /\nSitemap: '+SITE_URL+'sitemap.xml\n')
    print('Built twelve production pages in English and Serbian.')


if __name__ == '__main__':
    build()
