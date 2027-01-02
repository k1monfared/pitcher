#!/usr/bin/env python3
"""Turns site/wiki-src/*.log (loglog) into the wiki pages in site/wiki/.

In a source file the single top item is the page title, its children are
section headings and their children are the text. A text item that is only
pictures becomes a figure. A picture whose file ends in .mp4 is a narrated
feature clip: it becomes a video player, with the .vtt of the same name as
its captions. A section made of code items becomes one block.
With --check, nothing is written: it fails if a page is out of date.

Adapted from ImgEdt's scripts/build_wiki.py. The settings below are this app's.
"""
import html
import pathlib
import re
import struct
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "site/wiki-src"
OUT = ROOT / "site/wiki"
APP = "pitcher"
ICON = "../assets/favicon.svg"            # from a wiki page
HOME = "../index.html"
INSTALL = "../index.html#install"
REPO = "https://github.com/k1monfared/pitcher"
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def read_page(path):
    """(title, [(section, [text, ...]), ...]) from one loglog file."""
    title, sections = None, []
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        item = line.lstrip(" ")
        depth = (len(line) - len(item)) // 4
        if not item.startswith("- ") or depth > 2:
            raise SystemExit(f"{path.name}:{number}: expected '- ' at depth 0 to 2")
        text = item[2:].strip()
        if depth == 0 and title is None:
            title = text
        elif depth == 1 and title:
            sections.append((text, []))
        elif depth == 2 and sections:
            sections[-1][1].append(text)
        else:
            raise SystemExit(f"{path.name}:{number}: one title, then sections, then text")
    if not title or not sections:
        raise SystemExit(f"{path.name}: needs a title and a section")
    return title, sections


def slug(path):
    return re.sub(r"^\d+-", "", path.stem)


def filename(index, path):
    return "index.html" if index == 0 else slug(path) + ".html"


def inline(text):
    out = []
    for i, part in enumerate(text.split("`")):
        part = html.escape(part, quote=False)
        out.append(f"<code>{part}</code>" if i % 2 else LINK.sub(r'<a href="\2">\1</a>', part))
    return "".join(out)


def size(src):
    """Width and height of a PNG in the wiki, so the page does not jump as it loads."""
    path = OUT / src
    try:
        head = path.read_bytes()[:24]
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", head[16:24])
    except OSError:
        pass
    return 540, 1200


def media(alt, src):
    if src.endswith(".mp4"):
        track = src[:-4] + ".vtt"
        captions = (f'<track kind="captions" src="{track}" srclang="en" label="English">'
                    if (OUT / track).exists() else "")
        return (f'<figure class="clip"><video controls playsinline preload="metadata" width="360" height="800">'
                f'<source src="{src}" type="video/mp4">{captions}</video>'
                f"<figcaption>{html.escape(alt)}</figcaption></figure>")
    w, h = size(src)
    return f'<img src="{src}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy">'


def figure(text):
    return f'<div class="shots">{"".join(media(alt, src) for alt, src in IMAGE.findall(text))}</div>'


def body(sections):
    out = []
    for heading, texts in sections:
        out.append(f"<h2>{inline(heading)}</h2>")
        words = [t for t in texts if IMAGE.sub("", t).strip()]
        pictures = [t for t in texts if not IMAGE.sub("", t).strip()]
        if words and all(re.fullmatch(r"`[^`]+`", t) for t in words):
            out.append("<pre>" + html.escape("\n".join(t[1:-1] for t in words)) + "</pre>")
        elif len(words) > 2:
            out.append("<ul>" + "".join(f"<li>{inline(t)}</li>" for t in words) + "</ul>")
        else:
            out.extend(f"<p>{inline(t)}</p>" for t in words)
        if pictures:
            out.append(figure(" ".join(pictures)))
    return "\n".join(out)


def page(index, pages):
    path, title, sections = pages[index]
    nav = []
    for i, (other, name, _) in enumerate(pages):
        here = ' aria-current="page"' if i == index else ""
        nav.append(f'<li><a href="{filename(i, other)}"{here}>{html.escape(name)}</a></li>')
    steps = []
    if index > 0:
        steps.append(f'<a href="{filename(index - 1, pages[index - 1][0])}">Previous: {html.escape(pages[index - 1][1])}</a>')
    else:
        steps.append("<span></span>")
    if index + 1 < len(pages):
        steps.append(f'<a href="{filename(index + 1, pages[index + 1][0])}">Next: {html.escape(pages[index + 1][1])}</a>')
    kind = "image/svg+xml" if ICON.endswith(".svg") else "image/png"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}: {APP} documentation</title>
<link rel="icon" type="{kind}" href="{ICON}">
<link rel="stylesheet" href="wiki.css">
</head>
<body>
<header>
  <a class="name" href="{HOME}"><img src="{ICON}" alt="">{APP}</a>
  <a href="{INSTALL}">Install</a>
  <a href="{REPO}">Source</a>
</header>
<div class="layout">
<nav aria-label="Documentation">
  <input type="checkbox" id="menu">
  <label for="menu">All pages</label>
  <ul>{"".join(nav)}</ul>
</nav>
<main>
<h1>{html.escape(title)}</h1>
{body(sections)}
<p class="steps">{"".join(steps)}</p>
</main>
</div>
</body>
</html>
"""


def broken(name, text, names):
    """Links, pictures and clips in a page that lead nowhere in this repository."""
    bad = []
    for target in re.findall(r'(?:href|src)="([^"]+)"', text):
        if "://" in target:
            continue
        file = target.split("#")[0]
        if file in names or (OUT / file).exists():
            continue
        bad.append(f"{name}: {target}")
    return bad


def main():
    check = "--check" in sys.argv
    pages = [(p, *read_page(p)) for p in sorted(SOURCE.glob("*.log"))]
    built = {filename(i, p[0]): page(i, pages) for i, p in enumerate(pages)}
    bad = [b for name, text in built.items() for b in broken(name, text, built)]
    if bad:
        raise SystemExit("Broken links:\n" + "\n".join(bad))
    OUT.mkdir(exist_ok=True)
    stale = [n for n, t in built.items()
             if not (OUT / n).exists() or (OUT / n).read_text() != t]
    extra = [p.name for p in OUT.glob("*.html") if p.name not in built]
    if check:
        if stale or extra:
            raise SystemExit("Out of date: " + ", ".join(stale + extra))
    else:
        for name in stale:
            (OUT / name).write_text(built[name])
        for name in extra:
            (OUT / name).unlink()
    print(f"{len(built)} pages" + ("" if check else f", {len(stale)} written"))


if __name__ == "__main__":
    main()
