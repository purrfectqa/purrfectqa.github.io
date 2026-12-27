# PurrfectQA

Independent QA consulting by Tatiana Kashitsyna. The site provides English and Serbian versions, five service areas, selected work, professional background, and direct contact details.

The homepage also lists the tools used for API, data and QA work, and outlines four collaboration stages: product review, agreement on scope, testing, and handover. These sections share the existing typography and two-column layout, with no additional scripts or dependencies.

## Service packages

The original headline, portrait, wordmark, palette, local fonts and five service areas remain. A bordered contact action, a package link and a brief NDA statement clarify the first step. The header contains Work, About and FAQ. The original right-aligned service prompt is positioned with the introduction's shared grid rows. Service areas have optional deeper checks.

The homepage's package link opens a dialog using the existing sheet interaction. `packages.html` and `sr/packages.html` provide a standalone fallback. Packages are not an inline homepage section. Switching between package and contact dialogs keeps one modal open and restores focus to the original opener when closed. The legacy homepage `#packages` URL opens the same dialog.

`packages` in `source/content.json` holds the shared EUR fees and capacity: QA audit and roadmap (EUR 750, up to 25 hours, 1–2 weeks), fractional QA lead (EUR 1,200, up to 40 hours per calendar month), and QA in your team (EUR 3,200, up to 128 hours per calendar month). Both translations describe deliverables, limitations and meeting time. Package contact links retain their context in dialogs and standalone pages, including email subjects. The audit reserves up to two hours for one retest round within its total allowance. Monthly packages include meetings in the capacity and specify renewal notice. Changes require a written agreement before extra work.

NDA wording applies before confidential materials or access are shared. Client materials must not be uploaded to external AI tools without written permission. This is a working policy statement, not an assertion of a certification or automatic GDPR compliance.

Selected work includes the existing professional case descriptions and a clearly labelled independent Pro Anima AI-assisted QA portfolio project. The case links to the public repository and CI results; the homepage's AI tooling area links directly to the case. Fictional client examples and downloadable demonstration files have been removed. No private agreement, NDA, banking details or invoice files belong in this public repository.

Two short recommendation excerpts credit former colleagues Olga Shadura (QA Lead) and Konstantin Oborotov (Senior Frontend Engineer / Tech Lead). The original English wording is preserved on both language versions and links to the received recommendations on Tatiana's LinkedIn profile. Shared excerpts and attribution live in `source/content.json`.

The header's FAQ link opens a dialog on the homepage, with `faq.html` as a standalone fallback. It covers Belgrade working time (CET/CEST), overlap, remote work, packages, separately scoped hourly work at EUR 20–30, NDA, access, retesting, team calls and ownership of materials. All answers are visible when the FAQ opens.

## Call booking

`source/content.json` stores the Google Calendar booking-page URL and details for a free 30-minute introduction via Google Meet, using `purrfectqa.consulting@gmail.com`. Manage recurring hours and date exceptions in Google Calendar; the site directs visitors there for current availability and does not store a duplicate schedule. The public booking link appears beside the identity and in the contact dialog and page once a real booking-page URL is configured. A missing URL leaves the email contact available and hides the booking link.

Create the appointment schedule in the specified Google account, choose Google Meet, enable conflict checking against its calendar, then copy the actual booking-page link into `booking.url` and rebuild. The site only links to Google's booking page; it does not need calendar credentials, an embedded widget, or a contact backend. Booking URL validation accepts Google Calendar schedule links and `calendar.app.google` links.

## Build

Python 3.9 or later is required. No third-party Python packages are needed.

```sh
python source/build.py
```

The builder generates twelve HTML pages, the palette stylesheet, `robots.txt`, and `sitemap.xml`. Generated files are committed because GitHub Pages publishes the repository root. Rebuild after editing content, templates or versioned assets.

## Local preview

```sh
python -m http.server 8769 --bind 127.0.0.1
```

Open `http://127.0.0.1:8769/` or `http://127.0.0.1:8769/sr/`.

## Editing

- `source/content.json`: English and Serbian copy, contact details, and palette values.
- `source/build.py`: shared HTML templates and production metadata.
- `assets/field.css`: typography, header, responsive spacing, dialogs, and shared components.
- `assets/layout.css`: the approved desktop service layout.
- `assets/field.js`: service selection, language links, accessible dialogs, and email copying.
- `assets/fonts/`: locally served Geologica and Petrona fonts with their license files.

The portrait and original cat-Q geometry are retained. The palette uses petrol `#10252e`, peony `#f1a0ba`, and warm white `#f3eee6`. Social previews use the approved wordmark.

Language links update translated text, navigation targets, and metadata in the current document. Portrait and SVG elements stay in place. Browser Back/Forward is supported, and ordinary static navigation remains the fallback when enhanced language loading fails. Resource URLs are rooted at `/assets/` to stay stable across language paths.

About describes the independent consulting practice, both in the homepage dialog and on the standalone About page.

## Deployment

GitHub Pages serves the `main` branch from the repository root at https://purrfectqa.github.io/. Changes to `main` trigger the existing Pages deployment. `.nojekyll` keeps the site as plain static files. No external font service, analytics, contact backend, or package installation is required.

The comparison gallery and rejected design variants are not included in production. Technical comments, documentation, and commit messages use English. Public site content remains English and Serbian Latin.
