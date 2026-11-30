# getscenelabs.com

SceneLabs pages on the custom domain:

- https://getscenelabs.com/ : hub with doors to the work, a project page, and Picks
- https://getscenelabs.com/tv/ : SceneLabs TV (remote / channel-switching screening room)
- https://getscenelabs.com/studio/ : work and contact page (path kept so existing links do not break)
- https://getscenelabs.com/picks/ : SceneLabs Picks (The Prop Room)
- https://alyammahiaysha96-dev.github.io/scenelabs/ : Picks on GitHub Pages (use this while custom-domain HTTPS is pending)

TV and the work-page source of truth stays in `alyammahiaysha96-dev/alyammahiaysha96-dev.github.io` (`static/tv`, `static/studio`, media stored as base64 parts).
The hub lives in this repo at `hub/index.html`.
The Picks page is stored in this repo at `picks/index.html`.
`.github/workflows/deploy.yml` checks the portfolio folders out, decodes the media, copies the hub and `picks/`, applies `patch_site.py`
(canonical URLs, cross-links, hello@getscenelabs.com) and publishes to the `gh-pages` branch with a CNAME.
It runs on every push here, daily, and on manual dispatch.
