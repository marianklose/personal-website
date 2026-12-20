"""Build Firebase's directory indexes while keeping Quarto's file previews intact."""
import json
import re
import shutil
from pathlib import Path
from urllib.parse import urljoin, urlsplit


ROOT = Path(__file__).resolve().parent
SITE = ROOT / "_site"
OUTPUT = ROOT / "_hosting"
DOMAIN = "https://marian-klose.com"


def page_routes():
    """Use the same paths for the deployed pages and their permanent redirects."""
    config = json.loads((ROOT / "firebase.json").read_text(encoding="utf-8"))
    routes = {}
    for page in SITE.rglob("*.html"):
        path = "/" + page.relative_to(SITE).as_posix()
        for rule in config["hosting"]["redirects"]:
            match = re.fullmatch(rule["regex"], path)
            if match:
                dest = rule["destination"]
                routes[path] = dest.replace(":1", match[1]) if ":1" in dest else dest
                break
        else:
            raise ValueError(f"No clean URL configured for {path}")
    if not {"/", "/cv/", "/publications/", "/blog/"}.issubset(routes.values()):
        raise ValueError("Render all main pages before deploying")
    if len(set(routes.values())) != len(routes):
        raise ValueError("Multiple pages have the same clean URL")
    return routes


def build():
    routes = page_routes()

    def link(match):
        # Resolve against the original location, especially for posts.html,
        # which moves one level deeper to /blog/ along with its asset links.
        attr, url = match.groups()
        if url.startswith(("#", "?", "//")) or urlsplit(url).scheme:
            return match[0]
        parts = urlsplit(urljoin(original, url))
        target = routes.get(parts.path, parts.path)
        return attr + parts._replace(path=target).geturl() + '"'

    if OUTPUT.exists():
        if OUTPUT.resolve() != OUTPUT or not (OUTPUT / "index.html").is_file():
            raise RuntimeError("Unexpected hosting output directory")
        shutil.rmtree(OUTPUT)
    shutil.copytree(SITE, OUTPUT)
    for original, route in routes.items():
        page = OUTPUT / original[1:]
        target = OUTPUT / route[1:] / "index.html"
        if page != target:
            target.parent.mkdir(exist_ok=True, parents=True)
            page.rename(target)
        html = target.read_text(encoding="utf-8")
        html = re.sub(r'(\b(?:href|src)=")([^"]+)"', link, html)
        if original == "/posts.html":
            html = html.replace('name="quarto:offset" content="./"', 'name="quarto:offset" content="../"')
        # Include visible citations and BibTeX as well as HTML metadata.
        for path, dest in routes.items():
            html = html.replace(DOMAIN + path, DOMAIN + dest)
        target.write_text(html, encoding="utf-8", newline="\n")

    for name in ("sitemap.xml", "listings.json", "search.json"):
        file = OUTPUT / name
        data = file.read_text(encoding="utf-8")
        for path, dest in routes.items():
            if name == "search.json":
                # Search URLs are relative to Quarto's site offset.
                data = data.replace('"' + path[1:], '"' + (dest[1:] or "./"))
            else:
                data = data.replace(path, dest)
        file.write_text(data, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    build()
