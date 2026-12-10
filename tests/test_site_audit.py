from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


class MetadataParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.description = None
        self.robots = None
        self.h1 = []
        self.h2 = []
        self._heading = None
        self._buf = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("name") == "description":
            self.description = attrs.get("content")
        if tag == "meta" and attrs.get("name") == "robots":
            self.robots = attrs.get("content")
        if tag in ("h1", "h2"):
            self._heading = tag
            self._buf = []

    def handle_data(self, data):
        if self._heading:
            self._buf.append(data)

    def handle_endtag(self, tag):
        if tag == self._heading:
            text = " ".join("".join(self._buf).split())
            if tag == "h1":
                self.h1.append(text)
            else:
                self.h2.append(text)
            self._heading = None


def iter_pages():
    for path in ROOT.rglob("*.html"):
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
        parser = MetadataParser()
        parser.feed(path.read_text(encoding="utf-8", errors="replace"))
        yield path, parser


def test_every_page_has_description_and_single_h1():
    for path, page in iter_pages():
        assert page.description, f"missing meta description: {path.relative_to(ROOT)}"
        assert len(page.h1) == 1, f"expected one H1: {path.relative_to(ROOT)}"


def test_indexable_pages_have_unique_descriptions():
    descriptions = Counter()
    for path, page in iter_pages():
        is_stub = page.robots and "noindex" in page.robots.lower()
        if page.description and not is_stub:
            descriptions[page.description.lower()] += 1
    duplicates = {value: count for value, count in descriptions.items() if count > 1}
    assert not duplicates


def test_indexable_pages_have_answer_driven_headings():
    weak = []
    for path, page in iter_pages():
        is_stub = page.robots and "noindex" in page.robots.lower()
        if is_stub:
            continue
        headings = " ".join(page.h1 + page.h2)
        raw = path.read_text(encoding="utf-8", errors="replace")
        has_faq = "city-faq-section" in raw or "faq-item" in raw or "FAQPage" in raw
        has_q_heading = any(h.strip().endswith("?") for h in page.h2)
        has_answerish = bool(re.search(r"(What is|How (do|much|long|does|can)|Why (is|does)|Can a|Should I|Does )", headings))
        if not (has_faq or has_q_heading or has_answerish):
            weak.append(path.relative_to(ROOT).as_posix())
    assert not weak, "indexable pages without answer-driven H1/H2: " + ", ".join(weak)
