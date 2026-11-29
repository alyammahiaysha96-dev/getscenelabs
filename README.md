# getscenelabs.com

SceneLabs pages on the custom domain:

- https://getscenelabs.com/ : SceneLabs TV (remote / channel-switching screening room)
- https://getscenelabs.com/studio/ : SceneLabs studio portfolio
- https://getscenelabs.com/picks/ : SceneLabs Picks (The Prop Room)

TV and studio source of truth stays in `alyammahiaysha96-dev/alyammahiaysha96-dev.github.io` (`static/tv`, `static/studio`, media stored as base64 parts).
The Picks page is stored in this repo at `picks/index.html` (built from `/workspace/scenelabs-picks-v2`).
`.github/workflows/deploy.yml` checks the portfolio folders out, decodes the media, copies `picks/`, applies `patch_site.py`
(canonical URLs, cross-links, hello@getscenelabs.com) and publishes to the `gh-pages` branch with a CNAME.
It runs on every push here, daily, and on manual dispatch.
