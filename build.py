#!/usr/bin/env python3
"""Builds the self-contained index.html from the editable files in source/.

Usage:  python3 build.py
Reads   source/index.html, source/css/style.css, source/js/*.js, source/assets/
Writes  index.html (one file: styles, scripts and pictures are all inside it)

The result opens correctly anywhere: double-click, Vercel, GitHub Pages, Netlify,
or a plain file preview, with no folders to keep in the right place.
"""
import base64, mimetypes, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "source"

def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    if path.suffix == ".webp":
        mime = "image/webp"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()

def inline_assets(text: str) -> str:
    def repl(m):
        p = SRC / m.group(0)
        if not p.exists():
            sys.exit(f"Missing asset: {m.group(0)}")
        return data_uri(p)
    # only the pictures used by the page itself (not the social preview image)
    return re.sub(r"assets/img/(?!og-image)[\w\-.]+\.(?:webp|jpg|png)", repl, text)

html = (SRC / "index.html").read_text(encoding="utf-8")
css = (SRC / "css" / "style.css").read_text(encoding="utf-8")
cfg = (SRC / "js" / "config.js").read_text(encoding="utf-8")
main = inline_assets((SRC / "js" / "main.js").read_text(encoding="utf-8"))
for name, body in (("css", css), ("config.js", cfg), ("main.js", main)):
    if "</script" in body.lower() or "</style" in body.lower():
        sys.exit(f"{name} contains a closing tag that would break inlining")

html = html.replace('<link rel="stylesheet" href="css/style.css">', "<style>\n" + css + "\n</style>")
html = html.replace('<script src="js/config.js"></script>', "<script>\n" + cfg + "\n</script>")
html = html.replace('<script src="js/main.js"></script>', "<script>\n" + main + "\n</script>")
fav = base64.b64encode((SRC / "assets" / "favicon.svg").read_bytes()).decode()
html = html.replace('href="assets/favicon.svg"', f'href="data:image/svg+xml;base64,{fav}"')

for leftover in ('href="css/style.css"', 'src="js/'):
    if leftover in html:
        sys.exit(f"Could not inline: {leftover}")
(ROOT / "index.html").write_text(html, encoding="utf-8")
print(f"index.html written ({len(html)//1024} KB)")
