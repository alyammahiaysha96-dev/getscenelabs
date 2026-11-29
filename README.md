# getscenelabs.com

SceneLabs portfolios on the custom domain:

- https://getscenelabs.com/ : SceneLabs TV (remote / channel-switching screening room)
- https://getscenelabs.com/studio/ : SceneLabs studio portfolio

Source of truth stays in `alyammahiaysha96-dev/alyammahiaysha96-dev.github.io` (`static/tv`, `static/studio`, media stored as base64 parts).
`.github/workflows/deploy.yml` checks those folders out, decodes the media, applies `patch_site.py`
(canonical URLs, cross-links, hello@getscenelabs.com) and publishes to the `gh-pages` branch with a CNAME.
It runs on every push here, daily, and on manual dispatch.
