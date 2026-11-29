# getscenelabs.com

SceneLabs pages on the custom domain:

- https://getscenelabs.com/ : SceneLabs screening room (remote / channel-switching)
- https://getscenelabs.com/work/ : SceneLabs work / portfolio
- https://getscenelabs.com/studio/ : redirect to /work/ (old path kept so existing links do not break)
- https://getscenelabs.com/picks/ : SceneLabs Picks (The Prop Room)

The screening room and work-page source of truth stays in `alyammahiaysha96-dev/alyammahiaysha96-dev.github.io` (`static/tv`, `static/studio`, media stored as base64 parts).
`patch_site.py` copies the work page to `/work/`, writes the `/studio/` redirect, and removes personal names and the word "studio" from page copy before publish.
The Picks page is stored in this repo at `picks/index.html`.
`.github/workflows/deploy.yml` checks the portfolio folders out, decodes the media, copies `picks/`, applies `patch_site.py`
(canonical URLs, cross-links, hello@getscenelabs.com) and publishes to the `gh-pages` branch with a CNAME.
It runs on every push here, daily, and on manual dispatch.
