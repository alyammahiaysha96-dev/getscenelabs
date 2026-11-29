#!/usr/bin/env python3
"""Adapt the two portfolios for https://getscenelabs.com/ (TV at /, work at /work/).

Idempotent. Scrubs personal name and the word "studio" from page copy, then
writes a redirect at /studio/ to /work/. Fails if a forbidden string remains
in the served HTML/JS.
"""
from __future__ import annotations
import pathlib, re, sys

site = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "site")
OLD_TV = "https://alyammahiaysha96-dev.github.io/tv/"
NEW_TV = "https://getscenelabs.com/"
GMAIL, MAIL = "alyammahi.aysha96@gmail.com", "hello@getscenelabs.com"

# Personal name and "studio" must not appear in anything a client can see
# (title, meta, og, twitter, JSON-LD, alt, visible copy, JS strings).
FORBIDDEN = re.compile(
    r"aaesha|alyammahi|عائشة|اليماحي|studio|الاستوديو|استوديو",
    re.I,
)

COPY = [
    # Home — specific phrases first, then leftover name tokens
    ("The screening room of Aaesha Alyammahi", "The SceneLabs screening room"),
    (
        "I'm Aaesha. I write, generate and edit every frame myself, from the first story idea to the final cut, so your brand gets a cinematic ad without a film crew. Pick up the remote and flip through my reel.",
        "SceneLabs writes, generates and edits every frame, from the first story idea to the final cut, so your brand gets a cinematic ad without a film crew. Pick up the remote and flip through the reel.",
    ),
    ("© 2026 Aaesha Alyammahi · SceneLabs", "© 2026 SceneLabs · Dubai, UAE"),
    ("غرفة العرض الخاصة بعائشة اليماحي", "غرفة عرض SceneLabs"),
    (
        "أنا عائشة. أكتب كل لقطة وأولّدها وأحرّرها بنفسي، من أول فكرة للقصة حتى المونتاج النهائي، لتحصل علامتك التجارية على إعلان سينمائي من دون طاقم تصوير. أمسك جهاز التحكّم وتنقّل بين أعمالي.",
        "في SceneLabs نكتب كل لقطة ونولّدها ونحرّرها، من أول فكرة للقصة حتى المونتاج النهائي، لتحصل علامتك التجارية على إعلان سينمائي من دون طاقم تصوير. أمسك جهاز التحكّم وتنقّل بين الأعمال.",
    ),
    ("© 2026 عائشة اليماحي · SceneLabs", "© 2026 SceneLabs · دبي، الإمارات"),
    ("قصة الاستوديو &larr;", "المزيد من الأعمال &larr;"),
    ("Studio story &rarr;", "More work &rarr;"),
    ("Studio story →", "More work →"),
    ('data-i18n="studioLink"', 'data-i18n="workLink"'),
    ("studioLink:", "workLink:"),
    # Work page
    ("SceneLabs by Aaesha", "SceneLabs"),
    (
        "SceneLabs is the brand of Aaesha Alyammahi, a Dubai content creator and AI video creator turning products, foods and everyday objects into characters with a story.",
        "SceneLabs is a Dubai AI video creator turning products, foods and everyday objects into characters with a story.",
    ),
    (
        "Character-led AI films by Aaesha, a content creator and AI video creator from Dubai.",
        "Character-led AI films by SceneLabs, an AI video creator from Dubai.",
    ),
    ("Founded by Aaesha Alyammahi", "SceneLabs · Dubai, UAE"),
    ("أسستها عائشة اليماحي", "SceneLabs · دبي، الإمارات"),
    # Paths and leftover first-person author
    ('<meta name="author" content="SceneLabs">', '<meta name="author" content="SceneLabs">'),  # no-op if already set
    ("https://getscenelabs.com/studio/", "https://getscenelabs.com/work/"),
    ('href="/studio/"', 'href="/work/"'),
    (GMAIL, MAIL),
    (OLD_TV, NEW_TV),
]

REDIRECT = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>This page has moved · SceneLabs</title>
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url=/work/">
<link rel="canonical" href="https://getscenelabs.com/work/">
<script>location.replace("/work/");</script>
</head>
<body>
<p>This page has moved to <a href="/work/">getscenelabs.com/work</a>.</p>
</body>
</html>
"""

YOUTUBE_A = '<a href="https://www.youtube.com/@scenelabs0" target="_blank" rel="noopener" data-i18n="yt">YouTube</a>'
YOUTUBE_B = '<a href="https://www.youtube.com/@scenelabs0" target="_blank" rel="noopener">YouTube</a>'
WORK_LINK_A = YOUTUBE_A + '\n      <a href="/work/" data-i18n="workLink">More work &rarr;</a>'
WORK_LINK_B = YOUTUBE_B + '\n      <a href="/work/">More work &rarr;</a>'


def apply_copy(s: str) -> str:
    for old, new in COPY:
        if old == new:
            continue
        s = s.replace(old, new)
    # Catch any remaining personal-name tokens if wording drifted.
    s = re.sub(r"Aaesha Alyammahi", "SceneLabs", s)
    s = re.sub(r"\bAaesha\b", "SceneLabs", s, flags=re.I)
    s = re.sub(r"عائشة(?: اليماحي)?", "SceneLabs", s)
    return s


def add_work_link(s: str) -> str:
    if 'href="/work/"' in s and "More work" in s:
        return s
    if YOUTUBE_A + "\n    </div>" in s:
        return s.replace(YOUTUBE_A + "\n    </div>", WORK_LINK_A + "\n    </div>", 1)
    if YOUTUBE_B + "\n    </div>" in s:
        return s.replace(YOUTUBE_B + "\n    </div>", WORK_LINK_B + "\n    </div>", 1)
    return s


def write(path: pathlib.Path, s: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(s, encoding="utf-8")


def check(path: pathlib.Path) -> None:
    s = path.read_text(encoding="utf-8")
    hits = []
    for i, line in enumerate(s.splitlines(), 1):
        if FORBIDDEN.search(line):
            hits.append(f"{path}:{i}: {line.strip()[:200]}")
    if hits:
        sys.exit("forbidden string still present:\n" + "\n".join(hits))


def main() -> None:
    if not (site / "index.html").exists():
        sys.exit(f"missing home page at {site / 'index.html'}")
    work = site / "work"
    # Support a tree that was still assembled as site/studio/.
    if not (work / "index.html").exists() and (site / "studio" / "index.html").exists():
        # Only move if this is the full portfolio, not an already-written redirect.
        studio_index = (site / "studio" / "index.html").read_text(encoding="utf-8")
        if 'http-equiv="refresh"' not in studio_index and (site / "studio" / "app.js").exists():
            work.parent.mkdir(parents=True, exist_ok=True)
            if work.exists():
                sys.exit(f"{work} already exists; will not overwrite")
            (site / "studio").rename(work)

    if not (work / "index.html").exists():
        sys.exit(f"missing work page at {work / 'index.html'}")

    home = site / "index.html"
    write(home, add_work_link(apply_copy(home.read_text(encoding="utf-8"))))
    app = site / "app.js"
    if app.exists():
        write(app, apply_copy(app.read_text(encoding="utf-8")))

    write(work / "index.html", apply_copy((work / "index.html").read_text(encoding="utf-8")))
    work_app = work / "app.js"
    if work_app.exists():
        write(work_app, apply_copy(work_app.read_text(encoding="utf-8")))

    # Redirect must not use the word "studio" in visible or meta copy.
    studio_dir = site / "studio"
    if studio_dir.exists():
        for p in studio_dir.rglob("*"):
            if p.is_file() and p.relative_to(studio_dir).as_posix() != "index.html":
                p.unlink()
    write(studio_dir / "index.html", REDIRECT)

    to_check = [home, app, work / "index.html", work_app, studio_dir / "index.html"]
    to_check += [p for p in work.rglob("*") if p.suffix in {".html", ".js", ".css", ".json"}]
    seen = set()
    for p in to_check:
        if p.exists() and p.resolve() not in seen:
            seen.add(p.resolve())
            check(p)
    print("patched", site)


if __name__ == "__main__":
    main()
