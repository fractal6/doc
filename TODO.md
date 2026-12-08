# TODO

Follow-ups of the docs redesign. Not published (outside `docs/`).


## SEO outside this repo

- Submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools.
- `fractale.co/robots.txt` returns the app shell; serve a real `robots.txt` and `sitemap.xml` from the backend.
- Link the guides from the welcome page and the footer, which only link to the docs root today (`../fractal6-ui.elm/assets/html/welcome-en.html:515`, `../fractal6-ui.elm/src/Footbar.elm:50`).
- List Fractale on AlternativeTo and awesome-selfhosted; add the docs link and topics to the GitHub repositories.
- Fix `../fractal6.go/internal/i18n/en/main.go:3`, which links to the missing `doc.fractale.co/role/coordinator`.

## App behaviour to fix

- **Agile circles**: a Peer role should be able to create projects and labels in its **Agile** circle (and edit the boards). Today the backend forces the Coordinated rule for these checks (`../fractal6.go/web/auth/gbac.go`, `CheckNodesAuth` hardcodes `NodeModeCoordinated`), so in an Agile circle with no Coordinator only an Owner can.
    - Frontend: in the project form, when the project is created in an Agile circle, show a hint saying that **Allow peers to edit** is automatically on for Agile circles.
    - The guide `guides/organisation-types` (self-managing teams and sociocracy-style kits) is written as if the fix were in.
    - Once fixed, drop the exception stated in `docs/circle.*.md#governance`, `docs/start/what-can-i-do.*.md` (tip "Agile circles") and `shorts/doc.*.toml` ("Governance process", then `make quickdoc`). Decide whether templates follow.

## Later

- Per-page social cards (Material `social` plugin; needs Cairo in CI).
- Real `lastmod` dates (`git-revision-date-localized`; needs a full clone in CI).
- `llms.txt` for AI assistants.

- The CRM like exemple ? Or into a blog article from Alice usecase ?
- where to add simplified view "?v=embed" exist, useful for iframe integration for exemple.
- improve faq_dev -> introduce a compose and docker file to be able to make the project ready for yunohost and cloudron.
