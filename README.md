# www.mayanktayal.com

Source for the CA Mayank Tayal & Co. website. Netlify builds it with `python3 build.py` and publishes `dist/`.

- `static/` – pages and files served as they are (home page, RERA–IBC desk, offshore page, images, `tw.css`, `_redirects`, `_headers`).
- `content/services/` – service pages (markdown with front matter).
- `content/states/` – state RERA guides; `content/states.json` lists every state/UT with its official portal.
- `content/news/` – RERA news items, file name `YYYY-MM-DD-slug.md`.
- `content/guides/` – longer guides.
- `templates/` – shared head, header, footer and enquiry form/scripts.
- `docs/netlify-snippet-reference.html` – copy of the Google Ads tag + Call Now snippet that Netlify injects into every page (Snippet injection). Do not add it to page files, or it will appear twice.

Every news item and state page must link its official or reliable source in `sources:`. Items dated in the future are not published until that date.
