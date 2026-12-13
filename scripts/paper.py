"""Prepare the pinned Template input and verify the computed opening pages."""

import argparse
from html.parser import HTMLParser
import json
import re
from urllib.parse import unquote

from PIL import Image
from pypdf import PdfReader
import yaml

from binary_plates import FIGURES, NAMES, PAPER, ROOT, check, digest, require

OUTPUT = ROOT / "output"
REGISTRY = OUTPUT / "figures/figure_registry.json"


def registry():
    check()
    paper = yaml.safe_load((PAPER / "config.yaml").read_text())["paper"]
    require(paper["cover"]["image"] == "figures/cover.png", "Wrong cover")
    require(paper["frontmatter"] == [f"front_{name}.md" for name in NAMES[1:]],
            "Unexpected order for the four visual abstracts")
    entries = []
    for name in NAMES:
        path = FIGURES / f"{name}.png"
        if name == "cover":
            alt = paper["cover"]["alt"]
        else:
            source = (PAPER / f"front_{name}.md").read_text()
            alt, = re.findall(r"!\[([^\]]+)\]\(figures/" + name +
                              r"\.png\)\{#fig:" + name + r"\}", source)
        require(alt.strip(), f"Missing description of {name}")
        entries.append({"label": f"fig:{name}", "filename": path.name,
                        "alt_text": alt, "png_sha256": digest(path)})
    return {"schema_version": "textbook_binary_v1", "figures": entries}


def stage(entries):
    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    for entry in entries["figures"]:
        name = entry["filename"]
        (REGISTRY.parent / name).write_bytes((FIGURES / name).read_bytes())
    REGISTRY.write_text(json.dumps(entries, indent=2, sort_keys=True) + "\n")


class Figures(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            fields = dict(attrs)
            require(fields.get("alt", "").strip(), "Missing reader description")
            self.images.append(OUTPUT / "web" / unquote(fields["src"]))


def verify(entries):
    summary = json.loads((OUTPUT / "reports/validation_report.json").read_text())["summary"]
    require(summary["all_passed"] and not summary["figure_issues_count"], "Validation issues")
    require(entries == json.loads(REGISTRY.read_text()), "Figure registry has changed")
    reader = Figures()
    reader.feed((OUTPUT / "web/index.html").read_text())
    pdf, = (OUTPUT / "pdf").glob("*_combined.pdf")
    pages = PdfReader(pdf, strict=True).pages
    require(len(reader.images) == len(NAMES) and len(pages) >= 7, "Incomplete paper")
    for page, entry in enumerate(entries["figures"]):
        name = entry["filename"]
        require(digest(reader.images[page]) == entry["png_sha256"], f"HTML differs for {name}")
        embedded, = pages[page].images
        with Image.open(FIGURES / name) as original:
            require(original.size == embedded.image.size and
                    original.convert("RGB").tobytes() == embedded.image.convert("RGB").tobytes(),
                    f"Image mismatch for PDF page {page + 1}")
        print(f"Matched page {page + 1} and HTML to {name}")
    require("Contents" in pages[5].extract_text() and "Abstract" in pages[6].extract_text(),
            "Check contents and abstract order")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["stage", "verify"])
    (stage if parser.parse_args().action == "stage" else verify)(registry())
