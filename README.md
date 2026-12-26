# Gantrics Website

Static site for gantrics.com. No build step. GitHub Pages publishes `site/` on every push to `main`.

- `site/index.html` home, for contech marketers and founders: hero, what Gantrics is and why it matters, proof from the field, sponsor and advisory paths, a short bio, and a closing call to action. Construction Conversations is the podcast. Construction Briefs is the newsletter.
- `site/sponsor.html` sponsorship. Adjacency, not advertising. Spotlight, Featured, and Story Partner, with the live tier wording and prices.
- `site/advisory.html` Story Partner, plus advisory on its own.
- `site/score.html` Field Read. The live path is `/score`. Styles and behavior are `site/assets/score.css` and `site/assets/score.js`.
- `site/assets/site.css` brand system (Deep Navy #212C4A, Signal Yellow #EEE40A, paper #FAFAF7, ink #0E1322, Space Grotesk / Inter / JetBrains Mono).
- Logos and the favicon are in `site/assets/`.

`score.js` posts to the Field Read API on Railway. Tests must use `tests/field-read-mock-server.js` and must not call production.

Every page loads Plausible.

The nav and footer are the same blocks on `index.html`, `advisory.html`, `score.html`, and `sponsor.html`, except the `score.html` nav CTA href is `https://calendar.superhuman.com/book/11Uzy5z5d1FE8Wv8FV/jOgtm`. `python3 scripts/check-shared.py` fails if they differ beyond that. `.github/workflows/check-shared.yml` runs that check.

Preview with `python3 -m http.server 8742 --directory site`. That server does not map extensionless paths, so locally open `/score.html`, `/advisory.html`, and `/sponsor.html`. GitHub Pages serves `/score`, `/advisory`, and `/sponsor`.

`.github/workflows/deploy.yml` is two jobs. `build` uploads `site/`. `deploy` is a second job because `actions/deploy-pages` lists artifacts as soon as it starts, and that list is often still empty in the same job as the upload (`actions/deploy-pages#451`).

Content rules: no audience stats on the site. No total follower counts. No em dashes. No buzzwords. Spotlight and Featured show a price. Story Partner is a from price. Sponsor renewals stay anonymized.
