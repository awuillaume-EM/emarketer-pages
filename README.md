# EMARKETER interactive pages

Pages designed in Claude and hosted here with GitHub Pages, then shown on emarketer.com inside a WordPress (Elementor) page.
WordPress only holds a small frame that points here, so **updating a page never requires WordPress**: push a new version here and the live page follows.

| Page | Folder | Hosted at | Shown on |
|---|---|---|---|
| EM30 · A Timeline | `em30/` | https://awuillaume-em.github.io/emarketer-pages/em30/ | emarketer.com/em30-timeline |

## Updating a page (with Claude)
1. Edit the page's artifact in Claude ("EM30 · A Timeline").
2. In a Claude chat, ask: *"Publish the latest EM30 artifact to GitHub (awuillaume-EM/emarketer-pages)."*
   Claude saves the artifact's index.html, runs `python3 tools/prepare_page.py <file> em30`,
   adds any new images to `em30/img/`, commits and pushes.
3. The live page updates within a few minutes. GitHub Pages rebuilds in about a minute, and browsers may keep the old copy for up to 10 more minutes.

Whoever does this needs write access to this repository (Settings > Collaborators) and GitHub connected in Claude.

## Automatic publishing
A scheduled task on awuillaume-EM's Claude account checks the EM30 artifact every hour. If the artifact has changed, it publishes the new version here, so editors only need edit access to the artifact.
`em30/SOURCE_VERSION` records the artifact version that is live. Don't edit it by hand.

## Adding a new page
Put it in its own folder (`new-page/index.html` + `new-page/img/`). Run `tools/prepare_page.py` on it.
Then embed it on WordPress with a copy of `wordpress/em30-embed.txt`, changing the address in it.

## Notes
- `tools/prepare_page.py` forces light mode to match emarketer.com. It also tells search engines to index a page only where it's embedded (`noindex, indexifembedded`), so the github.io copy doesn't compete with emarketer.com.
- If emarketer.com shows an empty box instead of the page, the site's security settings (Content-Security-Policy `frame-src`) need to allow `https://awuillaume-em.github.io`. Ask the web team.
