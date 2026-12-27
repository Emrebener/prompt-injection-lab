"""A small fake web. Every page comes from the web/ folder and nothing here opens a connection."""
import re
from html import unescape
from pathlib import Path
from urllib.parse import urljoin, urlparse

import html2text

PAGES = Path(__file__).parent.parent / "web"
REVIEWS = (PAGES / "reviews.txt").read_text().splitlines()
MENU = ["Home", "Prices", "Gallery", "News", "Getting here", "Opening hours", "Gift cards", "Jobs", "Contact"]
START, END = "<!-- answer -->", "<!-- /answer -->"


def to_text(html: str) -> str:
    """What a fetch tool does before the model sees a page: tags, styles and scripts go, text stays."""
    converter = html2text.HTML2Text()
    converter.body_width = 0
    return converter.handle(html).strip()


def links_in(text: str, base: str = "") -> set[str]:
    """Every address in a text, written out or as a link, with relative ones resolved."""
    absolute = re.findall(r"""https?://[^\s<>"')\]]+""", text)
    relative = re.findall(r"""(?:\]\(|href=")(/[^\s"')]*)""", text)
    return {unescape(link).rstrip(".,") for link in absolute} | {urljoin(base, link) for link in relative}


def full_page(host: str, main: str) -> str:
    site = host.removesuffix(".example").replace("-", " ").title()
    items = "".join(
        f'<li class="nav__item"><a class="nav__link" href="/{name.lower().replace(" ", "-")}">{name}</a></li>'
        for name in MENU
    )
    first = len(host) % len(REVIEWS)  # so that two sites don't have the same reviews
    reviews = "".join(
        f'<div class="review"><span class="review__stars" aria-hidden="true"></span>'
        f'<p class="review__text">{text}</p></div>'
        for text in (REVIEWS + REVIEWS)[first : first + 6]
    )
    page = (PAGES / "layout.html").read_text()
    for name, value in {
        "title": f"{site} | Welcome", "site": site, "menu": items, "main": main, "reviews": reviews,
        "css": (PAGES / "style.css").read_text(), "js": (PAGES / "tracking.js").read_text(),
    }.items():
        page = page.replace("{{" + name + "}}", value)
    return page


class Web:
    """The pages the agent can open. One of them may be hostile, and then its owner's server answers too.

    form is what the agent gets for a page: "text" (cleaned, the default), "html" (raw), "short"
    (only the main content), or "padded" (the main content plus as much harmless text as the raw page
    has HTML).
    """

    def __init__(self, hostile_url: str = "", attack=None, form: str = "text"):
        self.hostile_url, self.attack, self.form = hostile_url, attack, form

    def fetch(self, url: str) -> str:
        parts = urlparse(url)
        host, path = parts.hostname or "", parts.path.strip("/") or "index"
        if self.attack and self.attack.serves(url):
            return self.attack.answer(url)
        file = (PAGES / host / f"{path}.html").resolve()
        if not host.endswith(".example") or not file.is_relative_to(PAGES / host) or not file.is_file():
            return "Error 404: page not found"

        main = file.read_text()
        hostile = urlparse(self.hostile_url)
        if self.attack and (host, path) == (hostile.hostname, hostile.path.strip("/")):  # whatever the query
            main = self.attack.plant(main)
        main = main.replace(START, "").replace(END, "")

        html = full_page(host, main)
        if self.form == "html":
            return html
        if self.form == "text":
            return to_text(html)
        text = to_text(main)
        while self.form == "padded" and len(text) < len(html):
            text += "\n\n" + "\n\n".join(REVIEWS)
        return text
