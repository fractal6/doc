# TODO

Follow-ups of the docs redesign. Not published (outside `docs/`).

## Docs to write

- **Email to a circle.** The backend turns an inbound email into a tension (`Mailing`, `../fractal6.go/web/handlers/mailer.go:219`): the sender must have an account with that email, and the local part of the address is the circle nameid with `/` for `#`. Open questions before documenting: is it a public feature, what is the address domain, where does the UI show the address.
- **The governance tension.** How a tension of type Governance changes a circle, a role or a mandate, and who can validate under each governance mode. Sources: `../fractal6-ui.elm/docs/node-governance.md`, `../fractal6.go/schema/graphql/fractal6.graphql:79` and `:680`.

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
