# Gantrics Website

Static site for gantrics.com. No build step. GitHub Pages publishes `site/` on every push to `main`.

- `site/index.html` home: audience, lineup, sponsorship, about, CTA. The lineup on the page is Construction Conversations, Construction Briefs, and Reviewed as Noted.
- `site/advisory.html` Story Partner, plus advisory on its own.
- `site/score.html` Field Read. The live path is `/score`. Styles and behavior are `site/assets/score.css` and `site/assets/score.js`.
- `site/assets/site.css` brand system (Deep Navy #212C4A, Signal Yellow #EEE40A, Space Grotesk / Inter / JetBrains Mono).
- Logos and the favicon are in `site/assets/`.

`score.js` posts to the Field Read API on Railway. Tests must use `tests/field-read-mock-server.js` and must not call production.

Every page loads Plausible.

Preview with `python3 -m http.server 8742 --directory site`. That server does not map extensionless paths, so locally open `/score.html` and `/advisory.html`. GitHub Pages serves `/score` and `/advisory`.

`.github/workflows/deploy.yml` is two jobs. `build` uploads `site/`. `deploy` is a second job because `actions/deploy-pages` lists artifacts as soon as it starts, and that list is often still empty in the same job as the upload (`actions/deploy-pages#451`).

Content rules: no total follower counts. The audience lines in the home page stat block are the approved claims; leave those numbers and sentences as they are. Spotlight and Featured show a price. Story Partner is a from price. Sponsor renewals stay anonymized. No em dashes. No buzzwords.
