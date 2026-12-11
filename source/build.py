"""Rebuilds ../index.html from page.html and sample.json. Run: python build.py"""
from pathlib import Path
here = Path(__file__).parent
page = (here / "page.html").read_text(encoding="utf-8")
sample = (here / "sample.json").read_text(encoding="utf-8")
(here.parent / "index.html").write_text(page.replace("/*SAMPLE*/", sample), encoding="utf-8")
print("Built index.html")
