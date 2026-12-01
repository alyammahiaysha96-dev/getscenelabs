#!/usr/bin/env python3
"""Adapt the two portfolios (copied from alyammahiaysha96-dev.github.io static/tv and static/studio)
for https://getscenelabs.com/ (hub at /, TV at /tv/, work page at /studio/). Idempotent; fails loudly if an anchor is missing."""
import pathlib, sys
site = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "site")
OLD, NEW = "https://alyammahiaysha96-dev.github.io/tv/", "https://getscenelabs.com/tv/"
GMAIL, MAIL = "alyammahi.aysha96@gmail.com", "hello@getscenelabs.com"

def edit(path, pairs):
    p = site / path; s = p.read_text(encoding="utf-8")
    for old, new, required in pairs:
        if new in s: continue
        if old not in s:
            if required: sys.exit(f"anchor missing in {path}: {old[:60]!r}")
            continue
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")

if not (site / "index.html").exists():
    sys.exit("hub missing at index.html")
hub = (site / "index.html").read_text(encoding="utf-8")
if 'href="/tv/"' not in hub or 'href="/studio/"' not in hub:
    sys.exit("hub is missing /tv/ or /studio/ doors")
if "https://go.getscenelabs.com/" not in hub:
    sys.exit("hub is missing the Picks URL (https://go.getscenelabs.com/)")

# TV (/tv/)
edit("tv/index.html", [
    (OLD, NEW, True),
    ('<a href="https://www.youtube.com/@scenelabs0" target="_blank" rel="noopener" data-i18n="yt">YouTube</a>\n    </div>',
     '<a href="https://www.youtube.com/@scenelabs0" target="_blank" rel="noopener" data-i18n="yt">YouTube</a>\n      <a href="/studio/" data-i18n="workLink">Work with us &rarr;</a>\n    </div>', False),
    ('<a href="https://www.youtube.com/@scenelabs0" target="_blank" rel="noopener">YouTube</a>\n    </div>',
     '<a href="https://www.youtube.com/@scenelabs0" target="_blank" rel="noopener">YouTube</a>\n      <a href="/studio/">Work with us &rarr;</a>\n    </div>', False),
])
tv = (site / "tv/index.html").read_text(encoding="utf-8")
if "/studio/" not in tv:
    sys.exit("work-with-us link not added to tv/index.html")

# Work page kept at /studio/ so existing links do not break
edit("studio/index.html", [
    ('<meta property="og:image" content="assets/video/poster.jpg">',
     '<meta property="og:image" content="https://getscenelabs.com/studio/assets/video/poster.jpg">\n<meta property="og:url" content="https://getscenelabs.com/studio/">\n<link rel="canonical" href="https://getscenelabs.com/studio/">', True),
    (GMAIL, MAIL, True),
    ('<span data-i18n="foot">Founded by Aaesha Alyammahi</span>',
     '<span data-i18n="foot">Founded by Aaesha Alyammahi</span>\n  <a href="/" style="color:inherit;text-decoration:none">SceneLabs home &rarr;</a>\n  <a href="/tv/" style="color:inherit;text-decoration:none">Watch the work &rarr;</a>', True),
])
edit("studio/app.js", [(GMAIL, MAIL, True)])

# Picks (/picks/) — shipped from this repo's picks/ folder
picks = site / "picks/index.html"
if not picks.exists():
    sys.exit("picks page missing at picks/index.html")
ps = picks.read_text(encoding="utf-8")
if "https://getscenelabs.com/picks/" not in ps:
    sys.exit("picks canonical/og URL missing")
if "https://wa.me/971502701314" not in ps:
    sys.exit("picks WhatsApp link missing")
print("patched", site)
