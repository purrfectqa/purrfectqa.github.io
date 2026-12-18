let config = JSON.parse(document.querySelector('#page-config').textContent);
const keys = Object.keys(config.scopes);
const media = window.matchMedia('(max-width: 860px)');
const query = new URLSearchParams(location.search);
const fragmentScope = location.hash.replace('#panel-', '');
let selected = keys.includes(query.get('scope')) ? query.get('scope') : null;
if (!selected && keys.includes(fragmentScope)) selected = fragmentScope;
let active = selected || 'requirements';
let selectedPackage = Object.hasOwn(config.packages, query.get('package')) ? query.get('package') : null;

const tabs = [...document.querySelectorAll('[data-topic]')];
const panes = [...document.querySelectorAll('[data-pane]')];
const mobileAreas = [...document.querySelectorAll('[data-mobile-area]')];
const tablist = document.querySelector('[data-topic-list]');
let mobileScrollFrame = 0;

function updateLinks() {
  document.querySelectorAll('[data-language-link]').forEach(link => {
    const url = new URL(link.getAttribute('href'), location.href);
    if (tablist && selected) url.searchParams.set('scope', selected);
    else url.searchParams.delete('scope');
    if (selectedPackage) url.searchParams.set('package', selectedPackage);
    else url.searchParams.delete('package');
    link.href = url.href;
  });
}

function updateURL() {
  const url = new URL(location.href);
  if (selected) url.searchParams.set('scope', selected);
  else url.searchParams.delete('scope');
  if (url.hash.startsWith('#panel-')) url.hash = '';
  try {
    history.replaceState(null, '', url);
  } catch {
    // Some file previews do not allow history changes. The controls still work.
  }
  updateLinks();
  if (window.parent !== window) {
    window.parent.postMessage({ type: 'purrfectqa:scope', scope: selected }, location.origin === 'null' ? '*' : location.origin);
  }
}

function paintDesktop() {
  tabs.forEach(tab => {
    const current = tab.dataset.topic === active;
    tab.toggleAttribute('data-active', current);
    tab.setAttribute('aria-selected', String(current));
    tab.tabIndex = current ? 0 : -1;
  });
  panes.forEach(pane => {
    const current = pane.dataset.pane === active;
    pane.toggleAttribute('data-active', current);
    pane.hidden = !current;
  });
}

function choose(key) {
  selected = key;
  active = key;
  paintDesktop();
  mobileAreas.forEach(area => { area.open = area.dataset.mobileArea === key; });
  updateURL();
}

function revealMobileArea(area, summary, previousTop) {
  window.scrollBy({ top: summary.getBoundingClientRect().top - previousTop, behavior: 'instant' });
  // Let disclosure layout, cancelled scrolling and keyboard focus settle first.
  mobileScrollFrame = requestAnimationFrame(() => {
    mobileScrollFrame = requestAnimationFrame(() => {
      mobileScrollFrame = 0;
      if (!media.matches || !area.open) return;
      const viewport = window.visualViewport;
      const height = viewport?.height || window.innerHeight;
      const bounds = area.getBoundingClientRect();
      const inset = (viewport?.offsetTop || 0) + Math.max(16, (height - bounds.height) / 2);
      const top = Math.max(0, window.scrollY + bounds.top - inset);
      const extraSpace = top - Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
      // Leave enough room to centre the last service as well.
      if (extraSpace > 0) area.parentElement.style.paddingBottom = Math.ceil(extraSpace) + 'px';
      window.scrollTo({
        top,
        behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'
      });
    });
  });
}

if (tablist) {
  tablist.setAttribute('role', 'tablist');
  const vertical = ['axis', 'side'].includes(document.body.dataset.layout);
  tablist.setAttribute('aria-orientation', vertical ? 'vertical' : 'horizontal');
  tabs.forEach(tab => {
    tab.setAttribute('role', 'tab');
    tab.setAttribute('aria-controls', 'panel-' + tab.dataset.topic);
    tab.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      choose(tab.dataset.topic);
    });
    tab.addEventListener('keydown', event => {
      if (event.altKey || event.ctrlKey || event.metaKey) return;
      const index = tabs.indexOf(tab);
      let next;
      if (event.key === (vertical ? 'ArrowDown' : 'ArrowRight')) next = tabs[(index + 1) % tabs.length];
      if (event.key === (vertical ? 'ArrowUp' : 'ArrowLeft')) next = tabs[(index - 1 + tabs.length) % tabs.length];
      if (event.key === 'Home') next = tabs[0];
      if (event.key === 'End') next = tabs[tabs.length - 1];
      if (event.key === ' ' || event.key === 'Enter') next = tab;
      if (!next) return;
      event.preventDefault();
      choose(next.dataset.topic);
      next.focus();
    });
  });
  panes.forEach(pane => {
    pane.setAttribute('role', 'tabpanel');
    pane.setAttribute('aria-labelledby', 'tab-' + pane.dataset.pane);
    pane.tabIndex = 0;
  });
  mobileAreas.forEach(area => {
    area.open = area.dataset.mobileArea === selected;
    const summary = area.querySelector('summary');
    summary.addEventListener('click', event => {
      if (!media.matches || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      cancelAnimationFrame(mobileScrollFrame);
      const top = summary.getBoundingClientRect().top;
      area.parentElement.style.paddingBottom = '';
      if (area.open) {
        area.open = false;
        selected = null;
        updateURL();
      } else {
        choose(area.dataset.mobileArea);
      }
      summary.focus({ preventScroll: true });
      if (area.open) revealMobileArea(area, summary, top);
      else window.scrollBy({ top: summary.getBoundingClientRect().top - top, behavior: 'instant' });
    });
    area.addEventListener('toggle', () => {
      if (!media.matches) return;
      if (area.open) {
        if (selected !== area.dataset.mobileArea) choose(area.dataset.mobileArea);
      } else if (selected === area.dataset.mobileArea && !mobileAreas.some(item => item.open)) {
        selected = null;
        updateURL();
      }
    });
  });
  paintDesktop();
  updateLinks();
  media.addEventListener('change', event => {
    const focused = document.activeElement;
    if (event.matches) {
      mobileAreas.forEach(area => { area.open = area.dataset.mobileArea === selected; });
      if (tabs.includes(focused) || focused.closest?.('[data-pane]')) {
        mobileAreas.find(area => area.dataset.mobileArea === active)?.querySelector('summary').focus();
      }
    } else if (focused.closest?.('[data-mobile-area]')) {
      tabs.find(tab => tab.dataset.topic === active)?.focus();
    }
  });
}

updateLinks();

function setContactCopy(service, packageKey = selectedPackage) {
  const copy = packageKey && Object.hasOwn(config.packages, packageKey)
    ? config.packages[packageKey]
    : service === 'tooling' ? config.toolingContact : config.contact;
  document.querySelectorAll('[data-contact-title]').forEach(title => { title.textContent = copy.title; });
  document.querySelectorAll('[data-contact-intro]').forEach(intro => { intro.textContent = copy.intro; });
  document.querySelectorAll('.email-address').forEach(link => {
    const subject = packageKey && Object.hasOwn(config.packages, packageKey)
      ? config.packages[packageKey].title
      : config.scopes[service]?.title;
    link.href = 'mailto:' + config.email + (subject ? '?subject=' + encodeURIComponent('PurrfectQA — ' + subject) : '');
  });
  if (!config.home && document.querySelector('[data-contact-title]')) document.title = copy.title + ' — PurrfectQA';
}
setContactCopy(selected);

let opener = null;
document.querySelectorAll('[data-sheet]').forEach(link => {
  const dialog = document.getElementById(link.dataset.sheet + '-dialog');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  link.setAttribute('aria-haspopup', 'dialog');
  link.addEventListener('click', event => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    const previous = document.querySelector('dialog[open]');
    if (!previous) opener = link;
    else if (previous !== dialog) previous.close();
    if (link.dataset.sheet === 'contact') {
      selectedPackage = link.dataset.contactPackage || null;
      setContactCopy(link.dataset.contactService || selected, selectedPackage);
      updateLinks();
    }
    dialog.querySelectorAll('[role="status"]').forEach(status => { status.textContent = ''; });
    if (link.dataset.sheet === 'work') {
      dialog.querySelectorAll('[data-case-entry]').forEach(entry => { entry.open = false; });
    }
    dialog.showModal();
    document.documentElement.classList.add('modal-open');
    dialog.scrollTop = 0;
    dialog.querySelector('h2').focus({ preventScroll: true });
  });
});

document.querySelectorAll('dialog').forEach(dialog => {
  dialog.querySelector('[data-close]').addEventListener('click', () => dialog.close());
  dialog.addEventListener('keydown', event => {
    if (event.key !== 'Tab') return;
    const controls = [...dialog.querySelectorAll('a[href], button:not([disabled]), summary, input:not([disabled]), textarea:not([disabled]), select:not([disabled]), [tabindex="0"]')]
      .filter(element => element.getClientRects().length && !element.closest('[hidden]'));
    const first = controls[0];
    const last = controls[controls.length - 1];
    if (!first) return;
    if (event.shiftKey && (document.activeElement === first || !controls.includes(document.activeElement))) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });
  dialog.addEventListener('close', () => {
    if (document.querySelector('dialog[open]')) return;
    document.documentElement.classList.remove('modal-open');
    if (opener?.isConnected) opener.focus({ preventScroll: true });
    opener = null;
  });
});

if (location.hash === '#packages') {
  document.querySelector('[data-sheet="packages"]')?.click();
}

document.querySelectorAll('[data-copy]').forEach(button => {
  button.addEventListener('click', async () => {
    const status = button.parentElement.querySelector('[role="status"]');
    try {
      await navigator.clipboard.writeText(config.email);
      status.textContent = config.copied;
    } catch {
      status.textContent = config.copyFailed;
    }
  });
});

if (location.hash.startsWith('#case-')) {
  const entry = document.getElementById(location.hash.slice(1));
  if (entry?.tagName === 'DETAILS') entry.open = true;
}

let languageRequest;
let documentPath = location.pathname;

function collectLanguageChanges(current, next, baseURL, changes) {
  if (current.nodeType !== next.nodeType || current.nodeName !== next.nodeName) {
    throw new Error('Language documents have different structures.');
  }
  if (current.nodeType === Node.TEXT_NODE) {
    if (current.nodeValue !== next.nodeValue) changes.push(() => { current.nodeValue = next.nodeValue; });
    return;
  }
  if (current.nodeType !== Node.ELEMENT_NODE) return;
  if (current.matches('img, svg, script')) return;
  if (current.getAttribute('role') === 'status') {
    changes.push(() => { current.textContent = ''; });
    return;
  }
  for (const name of ['aria-label', 'aria-current', 'lang', 'hreflang', 'title']) {
    const value = next.getAttribute(name);
    if (current.getAttribute(name) !== value) {
      changes.push(() => { if (value === null) current.removeAttribute(name); else current.setAttribute(name, value); });
    }
  }
  if (current.matches('a[href]')) {
    const href = new URL(next.getAttribute('href'), baseURL).href;
    if (current.href !== href) changes.push(() => { current.href = href; });
  }
  if (current.childNodes.length !== next.childNodes.length) {
    throw new Error('Language documents have different content structures.');
  }
  current.childNodes.forEach((child, index) => collectLanguageChanges(child, next.childNodes[index], baseURL, changes));
}

function updateLanguageMetadata(next) {
  document.documentElement.lang = next.documentElement.lang;
  document.title = next.title;
  const metadata = [...document.head.querySelectorAll('meta[name], meta[property]')];
  next.head.querySelectorAll('meta[name], meta[property]').forEach(meta => {
    const current = metadata.find(item => item.getAttribute('name') === meta.getAttribute('name') && item.getAttribute('property') === meta.getAttribute('property'));
    if (current) current.setAttribute('content', meta.getAttribute('content'));
  });
  next.head.querySelectorAll('link[rel="canonical"], link[rel="alternate"]').forEach(link => {
    const current = [...document.head.querySelectorAll('link[rel="canonical"], link[rel="alternate"]')]
      .find(item => item.rel === link.rel && item.hreflang === link.hreflang);
    if (current) current.href = link.getAttribute('href');
  });
}

async function switchLanguage(url, pushHistory = true) {
  languageRequest?.abort();
  const controller = new AbortController();
  languageRequest = controller;
  try {
    const response = await fetch(url.href, { signal: controller.signal, mode: 'same-origin', cache: 'no-cache' });
    if (!response.ok) throw new Error('Language page is unavailable.');
    const next = new DOMParser().parseFromString(await response.text(), 'text/html');
    const nextConfig = JSON.parse(next.querySelector('#page-config').textContent);
    if (JSON.stringify(Object.keys(nextConfig.scopes)) !== JSON.stringify(keys)) {
      throw new Error('Language pages have different service areas.');
    }
    const changes = [];
    for (const selector of ['.site-shell', '#work-dialog', '#about-dialog', '#faq-dialog', '#packages-dialog', '#contact-dialog']) {
      const current = document.querySelector(selector);
      const translated = next.querySelector(selector);
      if (!!current !== !!translated) throw new Error('Language page sections do not match.');
      if (current) collectLanguageChanges(current, translated, url, changes);
    }
    if (controller.signal.aborted) return;
    changes.forEach(change => change());
    config = nextConfig;
    document.querySelector('#page-config').textContent = JSON.stringify(nextConfig);
    updateLanguageMetadata(next);
    if (pushHistory) history.pushState(null, '', url);
    documentPath = url.pathname;
    const service = url.searchParams.get('scope');
    selected = keys.includes(service) ? service : null;
    selectedPackage = Object.hasOwn(config.packages, url.searchParams.get('package')) ? url.searchParams.get('package') : null;
    active = selected || 'requirements';
    paintDesktop();
    mobileAreas.forEach(area => { area.open = area.dataset.mobileArea === selected; });
    updateLinks();
    setContactCopy(selected);
  } catch (error) {
    if (error.name === 'AbortError') return;
    // Keep static language links as a fallback when enhanced navigation fails.
    if (pushHistory) location.assign(url.href);
    else location.reload();
  }
}

document.querySelectorAll('[data-language-link]').forEach(link => {
  link.addEventListener('click', event => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const url = new URL(link.href);
    if (url.origin !== location.origin || !['http:', 'https:'].includes(url.protocol)) return;
    event.preventDefault();
    if (link.lang === document.documentElement.lang) {
      languageRequest?.abort();
      return;
    }
    switchLanguage(url);
  });
});

window.addEventListener('popstate', () => {
  if (location.pathname !== documentPath) switchLanguage(new URL(location.href), false);
});
