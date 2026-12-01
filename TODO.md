# TODO

Follow-ups of the docs redesign. Not published (outside `docs/`).

## SEO outside this repo

- Submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools.
- `fractale.co/robots.txt` returns the app shell; serve a real `robots.txt` and `sitemap.xml` from the backend.
- Link the guides from the welcome page and the footer, which only link to the docs root today (`../fractal6-ui.elm/assets/html/welcome-en.html:515`, `../fractal6-ui.elm/src/Footbar.elm:50`).
- List Fractale on AlternativeTo and awesome-selfhosted; add the docs link and topics to the GitHub repositories.
- Fix `../fractal6.go/internal/i18n/en/main.go:3`, which links to the missing `doc.fractale.co/role/coordinator`.

## Later

- Per-page social cards (Material `social` plugin; needs Cairo in CI).
- Real `lastmod` dates (`git-revision-date-localized`; needs a full clone in CI).
- `llms.txt` for AI assistants.
- Use `docs/stylesheets/f6-anim.css` in the app welcome page.

- improve faq_dev -> introduce a compose and docker file to be able to make the project ready for yunohost and cloudron.
