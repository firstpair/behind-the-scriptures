#!/usr/bin/env python3
"""Compare headings, formats, links and page bounds for the local editions."""
from collections import Counter
from base64 import b64encode
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import json
import sys
from posixpath import dirname, join, normpath
import re
import subprocess as sp
import xml.etree.ElementTree as ET
from zipfile import ZipFile
from urllib.parse import unquote

root = Path(__file__).resolve().parents[1]
directory = (Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root/"editions")
base = directory/"behind-the-scriptures"
marker = directory/"VERSION.md"
press = dict(re.findall(r"^(\w+): (.+)$",marker.read_text(),re.M)) if marker.exists() else None
chapters = sorted((root/"book").glob("*.md"))
headings = [p.read_text().splitlines()[0][2:] for p in chapters]
assert len(headings)==len(set(headings))
people = ["Claude","Codex","Alexy Khrabrov"]
byline = "Claude, Codex and Alexy Khrabrov"
if press:
    assert press["edition"]=="full" and press["author"]==byline
    assert press["version_stamp"]==press["version"]+"-"+press["source_commit"]
    for kind in ["pdf","epub","html"]:
        assert (directory/press[kind+"_link"]).read_bytes()==base.with_suffix("."+kind).read_bytes()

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
trials=re.search(r'<script type="application/json" id="attribution-data">(.*?)</script>',html,re.S)
assert trials and json.loads(trials[1])==json.loads((root/"evidence/attribution.json").read_text())["trials"]
lions=re.search(r'<script type="application/json" id="esther-data">(.*?)</script>',html,re.S)
assert lions and json.loads(lions[1])==json.loads((root/"evidence/esther.json").read_text())
script,=re.findall(r"<script>(.*?)</script>",html,re.S)
assert script=="\n".join((root/("style/"+s+".js")).read_text() for s in ("crossings","attribution","reader"))
digest="sha256-"+b64encode(sha256(script.encode()).digest()).decode()
print("Reader script",digest)
assert html.count('<div class="tablebox">')==html.count("</table>")
assert all(not re.match(r"[0-9a-z-]+\.md",link) for link in r.links)
assert r.cover and r.heads[1:]==headings
assert len(r.ids)==len(set(r.ids))
for u in r.links:
    if u.startswith("#"): assert unquote(u[1:]) in r.ids, u
sources=Counter(u for f in chapters for u in re.findall(r'\]\((https://[^)]+)\)',f.read_text()))
assert not sources-Counter(r.links)
print(f"HTML has {len(headings)} sections, all internal links and {len(sources)} cited URLs.")
if press:
    groups=directory/press["html_chapters_dir"]
    readers={}
    for path in groups.glob("*.html"):
        reader=Reader()
        page=path.read_text()
        assert re.findall(r"<script>(.*?)</script>",page,re.S)==[script]
        reader.feed(page)
        assert len(reader.ids)==len(set(reader.ids)), path.name
        readers[path.name]=reader
    assert len(readers)==len(chapters)+1 and readers["index.html"].cover
    assert [readers[f].heads for f in sorted(readers) if f!="index.html"]==[[h] for h in headings]
    citations=Counter()
    for filename,reader in readers.items():
        for u in reader.links:
            if u.startswith("https://"):
                citations[u]+=1
                continue
            dest,_,anchor=u.partition("#")
            other=readers[dest or filename]
            assert not anchor or unquote(anchor) in other.ids,(filename,u)
    assert not sources-citations, sources-citations
    print(f"Checked all internal links, passages and citations across the {len(readers)} chapter files.")

with ZipFile(base.with_suffix(".epub")) as epub:
    assert epub.testzip() is None
    assert epub.namelist()[0]=="mimetype"
    assert epub.read("mimetype")==b"application/epub+zip"
    for f in epub.namelist():
        if f.endswith((".xhtml",".opf",".xml",".ncx")):ET.fromstring(epub.read(f))
    meta=ET.fromstring(epub.read("EPUB/content.opf"))
    creators=[n.text for n in meta.findall(".//{*}creator")]
    assert creators in (people,[byline]), creators
    ids={e.attrib["id"] for e in meta.iter() if "id" in e.attrib}
    for e in meta.findall(".//{*}meta"):
        if e.get("refines","").startswith("#"):assert e.attrib["refines"][1:] in ids,e.attrib
    docs=[ET.fromstring(epub.read(name)) for name in sorted(epub.namelist())
          if re.fullmatch("EPUB/text/ch[0-9]+.xhtml",name)]
    assert ["".join(d.find(".//{*}h1").itertext()) for d in docs]==headings
    assert sum(len(d.findall('.//{*}div[@class="edition-label"]')) for d in docs)==len(chapters)-4
    assert not sources-Counter(n.get("href") for d in docs for n in d.findall(".//{*}a"))
    css=epub.read("EPUB/styles/stylesheet1.css").decode()
    assert "background-color: #fff" in css and "color: #000" in css
    assert any(n.get("properties")=="cover-image" for n in meta.findall(".//{*}item"))
    xml={f:ET.fromstring(epub.read(f)) for f in epub.namelist() if f.endswith(".xhtml")}
    anchors={f:{n.get("id") for n in d.iter()} for f,d in xml.items()}
    for f,d in xml.items():
        for a in d.findall(".//{*}a"):
            link=a.get("href","")
            if link.startswith("https://"):continue
            path,_,anchor=unquote(link).partition("#")
            name=normpath(join(dirname(f),path)) if path else f
            assert name in anchors and (not anchor or anchor in anchors[name]),(f,link)
    manifest={n.get("id"):"EPUB/"+n.get("href") for n in meta.findall(".//{*}item")}
    order=[manifest[e.get("idref")] for e in meta.findall(".//{*}itemref")]
    has_imprint="firstpair-imprint" in manifest
    assert order[0].endswith("/cover.xhtml")
    if has_imprint:
        assert creators==[byline]
        assert order[1]==manifest["firstpair-imprint"]
        assert order[2:]==[manifest["nav"],*sorted(f for f in xml if re.search(r"/ch\d+\.xhtml$",f))]
        imprint=" ".join(" ".join(xml[order[1]].itertext()).split())
        assert byline in imprint and "firstpair.press" in imprint
        version,revision=re.search(r"Version (\S+) Source commit ([a-f0-9]{40})",imprint).groups()
        assert version.endswith(revision[:8]) and version in html and revision in html
        if press:
            assert version==press["version_stamp"] and revision.startswith(press["source_commit"])
    if press:assert has_imprint
print("EPUB author list, sections, citations, cover and black-on-white body style passed.")

pdf=base.with_suffix(".pdf")
info=sp.check_output(["pdfinfo",pdf]).decode()
assert (byline if has_imprint else ", ".join(people)) in info
text=sp.check_output(["pdftotext","-layout",pdf,"-"]).decode()
flat=" ".join(text.split())
for name in headings: assert name in flat,name
pages=text.rstrip("\f").split("\f")
assert "Contents" in pages[2] and "Contents" in pages[3]
assert "PROLOGUE" in pages[4]
if has_imprint:
    assert version in pages[1] and revision in pages[1] and "firstpair.press" in pages[1]
    assert "CHIEFSCIENTIST.ORG" in re.sub(r"\s","",pages[0]).upper()
    urls=set(re.findall(r"https://\S+",sp.check_output(["pdfinfo","-url",pdf]).decode()))
    assert "https://chiefscientist.org/" in urls
    assert set(sources)<=urls,set(sources)-urls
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
