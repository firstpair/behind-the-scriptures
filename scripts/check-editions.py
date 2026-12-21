#!/usr/bin/env python3
"""Compare headings, formats, links and page bounds for the local editions."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import subprocess as sp
import xml.etree.ElementTree as ET
from zipfile import ZipFile
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
base = root/"editions/behind-the-scriptures"
chapters = sorted((root/"book").glob("*.md"))
headings = [p.read_text().splitlines()[0][2:] for p in chapters]
assert len(headings)==len(set(headings))
people = ["Claude","Codex","Alexy Khrabrov"]

class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[]
        self.links=[]
        self.heads=[]
        self.h1=False
        self.cover=False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if "id" in a:self.ids.append(a["id"])
        if tag=="h1":self.h1=True
        if tag=="a" and "href" in a:self.links.append(a["href"])
        if tag=="img" and a["src"].startswith("data:image/png;base64,"):self.cover=True
        if tag in ("img","script") and "src" in a:assert a["src"].startswith("data:")
    def handle_endtag(self, tag):
        if tag=="h1":self.h1=False
    def handle_data(self, data):
        if self.h1:self.heads.append(data)

r=Reader()
html=base.with_suffix(".html").read_text()
r.feed(html)
embedded=re.search(r'<script type="application/json" id="crossing-data">(.*?)</script>',html,re.S)
assert embedded and json.loads(embedded[1])==json.loads((root/"evidence/crossings.json").read_text())
assert html.count('<div class="tablebox">')==html.count("</table>")
assert all(not re.match(r"[0-9a-z-]+\.md",link) for link in r.links)
assert r.cover and r.heads[1:]==headings
assert len(r.ids)==len(set(r.ids))
for u in r.links:
    if u.startswith("#"): assert unquote(u[1:]) in r.ids, u
sources=Counter(u for f in chapters for u in re.findall(r'\]\((https://[^)]+)\)',f.read_text()))
assert not sources-Counter(r.links)
print(f"HTML has {len(headings)} sections, all internal links and {len(sources)} cited URLs.")

with ZipFile(base.with_suffix(".epub")) as epub:
    assert epub.testzip() is None
    assert epub.namelist()[0]=="mimetype"
    assert epub.read("mimetype")==b"application/epub+zip"
    for f in epub.namelist():
        if f.endswith((".xhtml",".opf",".xml",".ncx")):ET.fromstring(epub.read(f))
    meta=ET.fromstring(epub.read("EPUB/content.opf"))
    assert [n.text for n in meta.findall(".//{*}creator")]==people
    docs=[ET.fromstring(epub.read(name)) for name in sorted(epub.namelist())
          if re.fullmatch("EPUB/text/ch[0-9]+.xhtml",name)]
    assert ["".join(d.find(".//{*}h1").itertext()) for d in docs]==headings
    assert not sources-Counter(n.get("href") for d in docs for n in d.findall(".//{*}a"))
    css=epub.read("EPUB/styles/stylesheet1.css").decode()
    assert "background-color: #fff" in css and "color: #000" in css
    assert any(n.get("properties")=="cover-image" for n in meta.findall(".//{*}item"))
print("EPUB author list, sections, citations, cover and black-on-white body style passed.")

pdf=base.with_suffix(".pdf")
info=sp.check_output(["pdfinfo",pdf]).decode()
assert ", ".join(people) in info
text=sp.check_output(["pdftotext","-layout",pdf,"-"]).decode()
flat=" ".join(text.split())
for name in headings: assert name in flat,name
pages=text.rstrip("\f").split("\f")
assert "PROLOGUE" in pages[3]
assert "\ufffd" not in text
bounds=ET.fromstring(sp.check_output(["pdftotext","-bbox",pdf,"-"]))
for num,p in enumerate(bounds.findall(".//{*}page"),1):
    words=p.findall(".//{*}word")
    assert len(words)>10,("empty or stranded heading",num)
    w,h=float(p.get("width")),float(p.get("height"))
    for word in words:
        x,y=float(word.get("xMax")),float(word.get("yMax"))
        assert x<=w and y<=h,(num,word.text)
        if num>2:assert 35<=float(word.get("xMin")) and x<=w-35,(num,word.text,x)
print(f"PDF title, authors, contents and text bounds passed on {len(pages)} pages.")
