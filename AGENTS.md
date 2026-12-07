# Fractale docs

User documentation for [Fractale](https://fractale.co), published at https://doc.fractale.co. MkDocs Material + `mkdocs-static-i18n`.

## Structure

- `docs/` - pages, one file per language: `page.en.md` and `page.fr.md` (link as `page.md`). English is the default; a missing `.fr.md` falls back to English.
  - `index` - landing page: a short intro, then navigation cards only.
  - `start/` - onboarding: how it works, quick start, who can do what.
  - `guides/` - typical situations, each with its layout and settings.
  - `tension`, `circle`, `projects`, `invitations`, `notifications`, `settings`, `glossary` - reference pages.
  - `_shorts/help.*.md` - Quick help, generated from `shorts/doc.*.toml`. Never edit by hand.
  - `stylesheets/` - `extra.css` (site layout) and the illustration primitives `f6-anim.css`, `f6-neo.css`, `f6-struct.css`. Each file documents its markup and class API in its header.
- `scenes/` - SVG snippets included with `--8<-- "name.html"`: `q-*` (home cards), `g-*` (guide cards and banners), `s-*` (organisation-structure diagrams), and animated scenes. Kept outside `docs/` so they are not published alone.
- `mkdocs.yml` - nav (and its `nav_translations` for French), extensions, i18n.
- `overrides/` - theme overrides.
- `scripts/check_docs.py` - docs lint behind `make check`.
- `TODO.md` - docs and SEO follow-ups (not published).

## Writing philosophy

- Write for a non-technical user who wants to know what happens and where to click. Drop backend mechanics, edge cases with no user impact and anything obvious.
- One H1, a one-sentence answer, then a scene, table or diagram, then the details. Tables over prose when comparing.
- Plain word first, Fractale term second; link the first use of a term to the glossary.
- Route from simple to structured: tensions and a board first, circles and roles as a later, optional step.
- Say a rule once, on its reference page, and link to it elsewhere.
- Every claim is verified, or left out: product behaviour against the code (`../fractal6.go`, `../fractal6-ui.elm`), the outside world against a primary source linked as a reference, with verbatim quotes.
- Use the exact UI labels from `../fractal6-ui.elm/i18n/i18n.toml`.
- Examples are abstract: no invented names of people or organisations. An organisation example is named after its structure; real methods and organisations appear only as cited sources.
- Sequences are written as steps, never as days or dates.
- "Organisation structure" is how an organisation works in real life; "layout" (« organigramme », « arbre de cercles ») is its tree of circles and roles in Fractale. Never "topology".
- Do not describe Fractale as a whole as "open source" or "free software"; say "a self-organisation platform".
- No screenshots: concepts are shown with scenes, structure diagrams or Mermaid (flows only).
- Cards: the bold title is the only link and names what the page covers. Home cards are questions a visitor asks.
- EN and FR stay parallel: same structure, same scenes, same explicit heading ids.

## Contracts

- The app links to doc pages and heading ids (`/tension`, `/circle/#authority`, `/circle/#<roletype>`), and so does the Quick help it ships: renaming a page or an id means updating the app and `shorts/doc.*.toml`.
- `_data/quickdoc.*.json` is copied into the app: keep its shape, and link Quick help entries to the docs with absolute URLs.
- Headings linked from another page carry an explicit id (`## Title { #id }`), identical in EN and FR. Quick help headings are linked from pages: keep them stable.
- The left sidebar is the only menu: never set `hide: [navigation]` on a page.
- An animated scene is followed by its user story (same text wherever it is used), and appears on at most one page per nav section.
- The starter kits in `guides/organisation-types` are the blueprint for a future organisation-template feature: keep their table shape.

## Commands

- `make dev` - live server on localhost:8008.
- `make build` - `mkdocs build --strict`; must pass with no warning.
- `make check` - front matter, EN/FR parity and scene usage, which the strict build does not catch. CI runs both.
- `make quickdoc` - regenerate the Quick help.
