#!/usr/bin/env python3
"""Builds the static site from src/data/*.yml and src/templates/*.html.

Usage (from the repository root or anywhere):
    pip install jinja2 pyyaml
    python3 src/build.py

The generated HTML files are written to the repository root and committed
together with the data files. GitHub Pages serves them as they are.
"""
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
LANGS = ("en", "tr")


def load(name):
    with open(SRC / "data" / f"{name}.yml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main():
    site = load("site")
    data = {
        "home": load("home"),
        "publications": load("publications"),
        "projects": load("projects"),
        "student_work": load("student_work"),
        "teaching": load("teaching"),
        "people": load("people"),
        "contact": load("contact"),
    }
    pubs = {p["id"]: p for p in data["publications"]["items"]}

    env = Environment(
        loader=FileSystemLoader(SRC / "templates"),
        autoescape=True,
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )

    def years(items):
        out = {}
        for item in sorted(items, key=lambda p: -int(p["year"])):
            out.setdefault(item["year"], []).append(item)
        return list(out.items())

    env.filters["by_year"] = years

    # One page per course, under the teaching page.
    teaching = next(p for p in site["pages"] if p["id"] == "teaching")
    course_pages = []
    for c in data["teaching"]["courses"]:
        if "slug" not in c:  # listed by name only
            continue
        items = [i for s in c["sections"] for i in s["items"]]
        c["decks"] = sum("pages" in i for i in items)
        course_pages.append({
            "id": c["slug"],
            "template": "course.html",
            "parent": teaching,
            "course": c,
            "path": {l: f"{teaching['path'][l]}{c['slug']}/" for l in LANGS},
            "title": {l: f"{c['name']} ({c['code']})" for l in LANGS},
            "in_nav": False,
        })

    written = []
    for lang in LANGS:
        other = "tr" if lang == "en" else "en"
        for page in site["pages"] + course_pages + [{"id": "404", "template": "404.html",
                                      "path": {"en": "/404.html", "tr": "/404.html"},
                                      "title": {"en": "404", "tr": "404"},
                                      "in_nav": False}]:
            if page["id"] == "404" and lang == "tr":
                continue
            template = env.get_template(page["template"])
            html = template.render(
                site=site,
                data=data,
                pubs=pubs,
                page=page,
                lang=lang,
                other=other,
                ui=site["ui"][lang],
                nav=[p for p in site["pages"] if p["in_nav"]],
            )
            path = page["path"][lang]
            out = ROOT / (path.lstrip("/") if path.endswith(".html") else path.lstrip("/") + "index.html")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(html, encoding="utf-8")
            written.append(out.relative_to(ROOT))

    for w in written:
        print("wrote", w)


if __name__ == "__main__":
    main()
